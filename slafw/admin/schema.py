from typing import Callable, Optional, Iterable, List
from slafw.libPrinter import Printer, PrinterModel
from slafw.admin.items import AdminItem


class AdminSchema:
    """
    Base class for menu schema which allows hiding individual menu items based on printer model

    Derive from this class and define a method for each item, decorated by one of the schema_* decorators
    """
    def __init__(self, printer: Printer):
        self._items = []
        # assuming insertion order of __dict__
        for si in self.__class__.__dict__.values():
            if not isinstance(si, AdminSchemaItem):
                continue
            item = si(self, printer)
            if item is not None:
                self._items.append(item)

    @property
    def items(self) -> List[AdminItem]:
        return self._items


class AdminSchemaItem:
    def __init__(self, factory: Callable[[AdminSchema], AdminItem], condition: Callable[[Printer], bool]):
        self._factory = factory
        self._condition = condition

    def __call__(self, schema: AdminSchema, printer: Printer) -> Optional[AdminItem]:
        if self._condition(printer):
            return self._factory(schema)
        return None


def schema_all(func):
    return AdminSchemaItem(func, lambda printer: True)


def schema_only_models(*models: Iterable[PrinterModel]):
    def wrapper(func):
        return AdminSchemaItem(func, lambda printer: printer.hw.printer_model in models)
    return wrapper


def schema_exclude_models(*models: Iterable[PrinterModel]):
    def wrapper(func):
        return AdminSchemaItem(func, lambda printer: printer.hw.printer_model not in models)
    return wrapper


def schema_custom(condition: Callable[[Printer], bool]):
    def wrapper(func):
        return AdminSchemaItem(func, condition)
    return wrapper
