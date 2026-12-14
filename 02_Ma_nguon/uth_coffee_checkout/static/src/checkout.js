/** @odoo-module **/
import { patch } from "@web/core/utils/patch";
import { user } from "@web/core/user";
import { parseFloat } from "@web/views/fields/parsers";
import { makeAwaitable, ask } from "@point_of_sale/app/utils/make_awaitable_dialog";
import { Component, useRef, onMounted, xml } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { CashMovePopup } from "@point_of_sale/app/components/popups/cash_move_popup/cash_move_popup";
import { ClosePosPopup } from "@point_of_sale/app/components/popups/closing_popup/closing_popup";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { HardwareProxy } from "@point_of_sale/app/services/hardware_proxy_service";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import OrderPaymentValidation from "@point_of_sale/app/utils/order_payment_validation";
import { generateQRCodeDataUrl } from "@point_of_sale/utils";
import { ConnectionLostError, RPCError } from "@web/core/network/rpc";

const approvals = new Map();
const notify = (pos, text) => pos.env.services.notification.add(text, {type:"warning"});
const money = n => Number(n).toLocaleString("vi-VN") + " ₫";
class PinDialog extends Component {
    static components = { Dialog };
    static props = ["title", "close", "getPayload"];
    static template = xml`
        <Dialog title="props.title" size="'sm'">
            <form t-on-submit.prevent="confirm" t-on-keydown.stop="onKey">
                <label for="uthPin" class="mb-2">Nhập mã PIN chung của quán</label>
                <input type="password" id="uthPin" inputmode="numeric" autocomplete="off"
                    maxlength="10" class="form-control form-control-lg text-center" t-ref="pin"/>
            </form>
            <t t-set-slot="footer">
                <button class="btn btn-primary btn-lg" t-on-click="confirm">Xác nhận</button>
                <button class="btn btn-secondary btn-lg" t-on-click="props.close">Hủy</button>
            </t>
        </Dialog>`;
    setup(){
        this.pin = useRef("pin");
        onMounted(()=>this.pin.el.focus());
    }
    onKey(e){ if(e.key==="Escape") this.props.close(); }
    confirm(){
        const el=this.pin.el;
        if (!/^[0-9]{6,10}$/.test(el.value)) {
            el.setCustomValidity("Nhập 6–10 chữ số.");
            el.reportValidity();
            return;
        }
        this.props.getPayload(el.value);
        el.value="";
        this.props.close();
    }
}
function enter(pos,title){return makeAwaitable(pos.dialog,PinDialog,{title});}
async function authorize(pos, action, payload, title) {
    if (["in","out","refund"].includes(action) && !(await user.hasGroup("point_of_sale.group_pos_manager"))) {
        notify(pos, "Chỉ quản lý được thực hiện nghiệp vụ này.");
        return;
    }
    const pin = await enter(pos, "PIN chung · " + title);
    if (!pin) return;
    const response = await pos.env.services.orm.call("pos.session", "uth_authorize",
        [[pos.session.id], action, pin, payload]);
    if (response.error) notify(pos, response.error);
    return response.ticket;
}
const drawer = HardwareProxy.prototype.openCashbox;
patch(HardwareProxy.prototype, {
    async openCashbox(action) {
        // Automatic opening is deferred to the confirmed server response.
        if (!action || !this.pos) return;
        await manualDrawer(this.pos);
    }
});
async function manualDrawer(pos) {
    const ticket = await authorize(pos, "drawer", [], "Mở két thủ công");
    if (!ticket) return;
    await pos.env.services.orm.call("pos.session","uth_drawer",[[pos.session.id],ticket]);
    if (pos.config.iface_cashdrawer && pos.hardwareProxy.printer) {
        await drawer.call(pos.hardwareProxy,"UTH");
    } else {
        notify(pos,"Đã xác thực mở két · Mô phỏng, chưa kết nối thiết bị.");
    }
}
patch(PosStore.prototype, {
    getSyncAllOrdersContext(orders, options) {
        const context = super.getSyncAllOrdersContext(orders, options);
        if (orders[0].state === "paid") context.uth_ticket = approvals.get(orders[0].uuid);
        return context;
    },
    async cashMove() {
        if (!await user.hasGroup("point_of_sale.group_pos_manager")) {
            return notify(this,"Chỉ quản lý được thu chi tiền trong két.");
        }
        return makeAwaitable(this.dialog,CashMovePopup);
    }
});
const transfer = line => line.payment_method_id.name === "Chuyển khoản ngân hàng";
patch(OrderPaymentValidation.prototype, {
    async shouldHideValidationBehindFeedbackScreen() {
        const o = this.order;
        const refund = o.priceIncl < 0 || o.lines.some(l => l.qty < 0 || l.refunded_orderline_id)
            || this.paymentLines.some(l => l.amount < 0);
        const cash = this.paymentLines.some(l => l.payment_method_id.is_cash_count && l.amount);
        if (!refund && this.paymentLines.some(transfer)) {
            if (o.change && !cash) return notify(this.pos,"Kiểm tra lại số tiền chuyển khoản.");
            if (!await ask(this.pos.dialog, {title:"Xác nhận chuyển khoản DEMO",
                body:"Đã kiểm tra và nhận đủ khoản chuyển " +
                    money(this.paymentLines.filter(transfer).reduce((a,l)=>a+l.amount,0)) + "?",
                confirmLabel:"Đã nhận tiền", cancelLabel:"Chưa nhận"})) return;
        }
        if (refund || cash || o.change) {
            const lines = this.paymentLines.filter(l=>l.amount && !l.is_change)
                .map(l=>[l.payment_method_id.id, Math.round(l.amount)])
                .sort((a,b)=>a[0]-b[0] || a[1]-b[1]);
            const ticket = await authorize(this.pos,refund?"refund":"sale",
                [o.uuid,Math.round(o.priceIncl),lines], (refund?"Hoàn tiền ":"Thu tiền ") + money(o.priceIncl));
            if (!ticket) return;
            approvals.set(o.uuid,ticket);
        }
        try {
            const next = this.nextPage;
            this.pos.env.services.ui.block();
            const result = await this.finalizeValidation();
            if (result === false || result instanceof RPCError || o.state === "draft") return;
            if (cash && this.pos.config.iface_cashdrawer) await drawer.call(this.pos.hardwareProxy);
            this.pos.navigate(next.page,next.params);
        } finally {
            this.pos.env.services.ui.unblock();
            approvals.delete(o.uuid);
        }
    },
    handleValidationError(error) {
        if (error instanceof ConnectionLostError) {
            this.order.state = "draft";
            notify(this.pos,"Mất kết nối. Kiểm tra trạng thái đơn trên máy chủ trước khi thu lại.");
            return false;
        }
        return super.handleValidationError(error);
    }
});
patch(CashMovePopup.prototype, {
    async confirm() {
        const {type,reason} = this.state;
        const amount = parseFloat(this.state.amount);
        if (!amount || !reason.trim()) return notify(this.pos,"Nhập số tiền và lý do.");
        this.uthTicket = await authorize(this.pos,type,[String(Math.round(amount)),reason.trim()],
            (type==="in"?"Thu ":"Chi ")+money(amount));
        if (this.uthTicket) return super.confirm();
    },
    _prepareTryCashInOutPayload(type, amount, reason, partnerId, extras) {
        return super._prepareTryCashInOutPayload(type, amount, reason, partnerId,
            {...extras,uth_ticket:this.uthTicket});
    }
});
patch(ClosePosPopup.prototype, {
    async downloadSalesReport() {
        if (await user.hasGroup("point_of_sale.group_pos_manager")) return super.downloadSalesReport();
        return this.report.doAction("uth_coffee_checkout.shift_report",[this.pos.session.id]);
    },
    async closeSession() {
        if (!await this.pos.pushOrdersWithClosingPopup()) return;
        const counted = parseFloat(this.state.payments[this.props.default_cash_details.id].counted);
        const pairs = this.bankPaymentMethodDiffPairs;
        if (!this.props.is_manager && this.getMaxDifference()) {
            return notify(this.pos,"Cần quản lý xử lý chênh lệch cuối ca.");
        }
        const ticket = await authorize(this.pos,"close",[String(Math.round(counted)),pairs],
            "Đóng ca · Đã đếm "+money(counted));
        if (!ticket) return;
        await this.pos.env.services.orm.call("pos.session","uth_close",
            [[this.pos.session.id],counted,this.state.notes || "",pairs,ticket],
            {context:{device_identifier:this.pos.device.identifier}});
        this.pos._resetConnectedCashier();
        this.pos.session.state="closed";
        localStorage.removeItem("pos.session."+this.pos.config.id);
        this.pos.router.close();
    }
});

function preview(order, bank) {
    const win = window.open("", "_blank");
    if (!win) return;
    win.opener = null;
    const doc = win.document;
    const heading = bank ? "YÊU CẦU THANH TOÁN" : "PHIẾU CHẾ BIẾN";
    doc.title = heading + " · UTH Coffee";
    const style = doc.createElement("style");
    style.textContent = "body{font:17px system-ui;max-width:390px;margin:32px auto;color:#212923;padding:16px}h2{text-align:center}p{margin:8px 0}hr{border:0;border-top:1px dashed #888}img,button{display:block;margin:14px auto}button{padding:12px 32px;border:none;background:#17594c;color:white;border-radius:6px}@media print{button{display:none}body{margin:0;padding:0}}";
    doc.head.append(style);
    const add = (tag,text="") => {
        const node = doc.createElement(tag);
        node.textContent = text;
        doc.body.append(node);
        return node;
    };
    add("h2","UTH Coffee");
    add("h2",heading);
    const ref = order.pos_reference || order.tracking_number || order.uuid.slice(0,8);
    add("p","Đơn "+ref+" · Bàn "+((order.table_id || order.self_ordering_table_id)?.table_number ?? "—"));
    add("p","Giờ đặt "+(order.date_order?.toFormat?.("dd/MM/yyyy HH:mm") || order.date_order || "—"));
    add("hr");
    for (const l of order.lines) {
        add("p",l.qty+" × "+l.product_id.display_name+(bank?" · "+money(l.priceIncl):""));
        if (l.customerNote) add("p",l.customerNote);
        if (l.note && l.note !== "[]") add("p",l.note);
    }
    add("hr");
    if (bank) {
        const amount=order.payment_ids.filter(transfer).reduce((n,l)=>n+l.amount,0);
        add("p","Tổng đơn "+money(order.priceIncl));
        add("h3","Chuyển khoản "+money(amount));
        const value="DEMO UTH "+ref+" "+Math.round(amount)+" VND";
        add("p",value);
        const img=add("img");
        img.src=generateQRCodeDataUrl(value);
        img.width=205;
        add("h2","DEMO · CHỜ THANH TOÁN");
        add("p","Mã minh họa, không chuyển tiền thật.");
    }
    add("button","In phiếu").onclick=()=>win.print();
}
patch(PaymentScreen.prototype,{
    get uthBank(){return this.paymentLines.some(l=>transfer(l) && l.amount>0);},
    uthPrint(){preview(this.currentOrder,true);},
    openCashbox(){return manualDrawer(this.pos);}
});
patch(ControlButtons.prototype,{
    uthKitchen(){preview(this.pos.getOrder(),false);},
    uthDrawer(){return manualDrawer(this.pos);},
    async uthChange(){
        if (!await user.hasGroup("base.group_system")) return notify(this.pos,"Chỉ Admin được đổi PIN.");
        const first=await enter(this.pos,"Đặt PIN mới · 6–10 chữ số");
        if (!first) return;
        const second=await enter(this.pos,"Nhập lại PIN mới");
        if (first!==second) return notify(this.pos,"Hai lần nhập không khớp.");
        await this.pos.env.services.orm.call("uth.pin.policy","change_shop_pin",[first]);
        this.notification.add("Đã cập nhật PIN chung.",{type:"success"});
    }
});
