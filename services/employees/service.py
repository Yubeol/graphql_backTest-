from typing import Optional, List

from sqlalchemy.orm import Session

from models.employees.model import Employees
from schema.employees.schema import EmployeeInput, Employee
from repositories.employees.repositoy import EmployeesRepository


class EmployeesService:

    def __init__(self):
        self.repository = EmployeesRepository()

    def to_graphql(self, employee: Employees) -> Employee:
        return Employee(
            id=employee.id,
            name=employee.name,
            email=employee.email,
            job=employee.job,
            pay=employee.pay
        )

    def get_all_employees(self, db: Session) -> List[Employee]:
        rows = self.repository.find_all(db)
        return [self.to_graphql(row) for row in rows]

    def get_employee_by_id(self, db: Session, id: int) -> Optional[Employee]:
        row = self.repository.find_by_id(db, id)
        if row is None:
            return None
        return self.to_graphql(row)

    def create_employee(self, db: Session, employee_input: EmployeeInput) -> Employee:
        row = self.repository.create(db, employee_input)
        return self.to_graphql(row)

    def update_employee(self, db: Session, id: int, employee_input: EmployeeInput) -> Optional[Employee]:
        row = self.repository.find_by_id(db, id)
        if row is None:
            raise ValueError("Employee not found")
        updated_employee = self.repository.update(db, id, employee_input)
        return self.to_graphql(updated_employee)

    def delete_employee(self, db: Session, id: int) -> Optional[int]:
        row = self.repository.find_by_id(db, id)
        if row is None:
            raise ValueError("Employee not found")
        return self.repository.delete(db, id)