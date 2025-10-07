/** @odoo-module **/
import { patch } from "@web/core/utils/patch";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { CustomButton } from "../control_buttons/custom_button";

patch(ControlButtons, {
    components: {
        ...ControlButtons.components,
        CustomButton,
    },
});
