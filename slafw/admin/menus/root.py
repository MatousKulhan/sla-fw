# This file is part of the SLA firmware
# Copyright (C) 2020-2022 Prusa Development a.s. - www.prusa3d.com
# SPDX-License-Identifier: GPL-3.0-or-later

from slafw.libPrinter import Printer, PrinterModel
from slafw.admin.control import AdminControl
from slafw.admin.items import AdminAction
from slafw.admin.menu import AdminMenu
from slafw.admin.schema import AdminSchema, schema_all, schema_only_models
from slafw.admin.menus.settings.root import SettingsRoot
from slafw.admin.menus.hardware.root import HardwareRoot
from slafw.admin.menus.firmware.root import FirmwareRoot
from slafw.admin.menus.only_m1.root import OnlyM1Root


class RootMenu(AdminMenu):
    def __init__(self, control: AdminControl, printer: Printer):
        super().__init__(control)

        class RootSchema(AdminSchema):
            @schema_all
            def item_leave(_):
                return AdminAction("<b>Leave admin</b>", self.exit, "back_arrow_white")

            @schema_all
            def item_settings(_):
                return AdminAction("Settings", lambda: self.enter(SettingsRoot(self._control, printer)), "settings_color")

            @schema_all
            def item_hardware(_):
                return AdminAction("Hardware", lambda: self.enter(HardwareRoot(self._control, printer)), "usb_color")

            @schema_all
            def item_firmware(_):
                return AdminAction("Firmware", lambda: self.enter(FirmwareRoot(self._control, printer)), "firmware-icon")

            @schema_only_models(PrinterModel.M1)
            def item_only_m1(_):
                return AdminAction("Only M1 feature", lambda: self.enter(OnlyM1Root(self._control, printer)), "firmware-icon")

        self.add_schema_items(RootSchema(printer))
