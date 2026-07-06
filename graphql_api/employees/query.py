from typing import List, Optional
import strawberry
from strawberry.types import Info

from schema.employees.schema import Employee, EmployeeInput
from services.employees.service import EmployeesService

service = EmployeesService()


@strawberry.type
class Query:

    @strawberry.field
    def employeeGetAll(self, info: Info) -> List[Employee]:
        db = info.context["db"]
        return service.get_all_employees(db)

    @strawberry.field
    def employeeGetOne(self, info: Info, id: strawberry.ID) -> Optional[Employee]:
        db = info.context["db"]
        return service.get_employee_by_id(db, int(id))