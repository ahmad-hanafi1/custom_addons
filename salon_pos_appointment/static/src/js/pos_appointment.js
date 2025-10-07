/** @odoo-module **/
import { PosComponent } from "point_of_sale.PosComponent";
import Registries from "point_of_sale.Registries";
import { useListener } from "@web/core/utils/hooks";
import { useRef } from "@odoo/owl";

class AppointmentButton extends PosComponent {
    setup() {
        super.setup();
        useListener("click", this.showAppointments);
        this.popup = useRef("appointment_popup");
        this.state = { appointments: [] };
    }
    async showAppointments() {
        const appointments = await this.rpc({
            route: "/pos/appointments",
            params: {},
        });
        this.state.appointments = appointments;
        this.showPopup("PosAppointmentPopup", { appointments });
    }
}
AppointmentButton.template = "AppointmentButton";
Registries.Component.add(AppointmentButton);

// Ensure universal placement:
import { ProductScreen } from "point_of_sale.ProductScreen";
ProductScreen.addControlButton({
    component: AppointmentButton,
    condition: () => true,
    position: "left",
});
