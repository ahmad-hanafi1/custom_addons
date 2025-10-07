
import { Component } from "@odoo/owl";
import { usePos } from "@point_of_sale/app/store/pos_hook";
import { useService } from "@web/core/utils/hooks";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";

export class CustomButton extends Component {
    static template = "custom_pos.CustomButton";
    static props = {
        icon: { type: String, optional: true },
        label: { type: String, optional: true },
        class: { type: String, optional: true },
    };
    static defaultProps = {
        label: "Custom Button",
        class: "",
    };

    setup() {
        this.pos = usePos();
        this.dialog = useService("dialog");
    }
    onClick() {
        this.trigger();
    }
    async trigger() {
        this.dialog.add(AlertDialog, {
            title: "Custom Button",
            body: "A custom body indeed",
        });
    }
}
