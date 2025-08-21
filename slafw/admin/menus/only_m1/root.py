from slafw.libPrinter import Printer, PrinterModel
from slafw.admin.control import AdminControl
from slafw.admin.items import AdminLabel
from slafw.admin.menu import AdminMenu
from slafw.admin.schema import AdminSchema, schema_only_models


class OnlyM1Root(AdminMenu):
    def __init__(self, control: AdminControl, printer: Printer):
        super().__init__(control)

        class OnlyM1Schema(AdminSchema):
            @schema_only_models(PrinterModel.M1)
            def item_label(self):
                return AdminLabel("Only M1 Feature")

        # we should not be able to get to this menu if model is not M1,
        # but if we do, back should probably be available
        self.add_back()
        self.add_schema_items(OnlyM1Schema(printer))
