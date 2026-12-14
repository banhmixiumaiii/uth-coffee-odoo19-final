import { LandingPage } from "@pos_self_order/app/pages/landing_page/landing_page";
import { ProductListPage } from "@pos_self_order/app/pages/product_list_page/product_list_page";
import { patch } from "@web/core/utils/patch";

const portraitDirectory = "/uth_coffee_management/static/src/img/self_order/portrait";
const portraitBanners = new Map([
    [926, "banner-926.webp"],
    [927, "banner-927.webp"],
    [928, "banner-928.webp"],
]);

function hasUthCoffeeBranding() {
    return document.body.classList.contains("uth-coffee-self-order");
}

patch(ProductListPage.prototype, {
    get uthCoffeeBranding() {
        return hasUthCoffeeBranding();
    },
});

patch(LandingPage.prototype, {
    get uthCoffeeBranding() {
        return hasUthCoffeeBranding();
    },

    uthPortraitUrl(imageId) {
        const filename = portraitBanners.get(imageId);
        return filename && `${portraitDirectory}/${filename}`;
    },

    uthUseLandscapeFallback(event) {
        const image = event.currentTarget;
        const portraitSource = image.previousElementSibling;
        if (portraitSource?.hasAttribute("srcset") && image.currentSrc !== image.src) {
            // Stop offering the failed portrait source so <picture> selects the original image.
            portraitSource.removeAttribute("srcset");
        }
    },
});
