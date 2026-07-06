import strawberry
from strawberry.types import Info

from schema.employees.schema import Employee, EmployeeInput
from services.employees.service import EmployeesService

service = EmployeesService()


@strawberry.type
class Mutation:

    @strawberry.mutation
    def createEmployee(self, info: Info, input: EmployeeInput) -> Employee:
        db = info.context["db"]
        return service.create_employee(db, input)

    @strawberry.mutation
    def updateEmployee(self, info: Info, id: strawberry.ID, input: EmployeeInput) -> Employee:
        db = info.context["db"]
        return service.update_employee(db, int(id), input)

    @strawberry.mutation
    def deleteEmployee(self, info: Info, id: strawberry.ID) -> bool:
        db = info.context["db"]
        result = service.delete_employee(db, int(id))
        return result is not None