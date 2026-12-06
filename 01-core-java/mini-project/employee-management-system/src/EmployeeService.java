import java.util.*;

public class EmployeeService {

    private List<Employee> employees = new ArrayList<>();

    public void addEmployee(Employee employee) {
        employees.add(employee);
    }

    public List<Employee> getAllEmployees() {
        return employees;
    }

    public Employee findEmployee(int id) {

        for (Employee employee : employees) {

            if (employee.getId() == id) {
                return employee;
            }
        }

        return null;
    }
    public boolean deleteEmployee(int id) {

        Employee employee = findEmployee(id);

        if (employee != null) {
            employees.remove(employee);
            return true;
        }

        return false;
    }


    public List<Employee> findByDepartment(String department) {

        return employees.stream()
                .filter(employee ->
                        employee.getDepartment()
                                .equalsIgnoreCase(department))
                .toList();
    }


    public double averageSalary() {

        return employees.stream()
                .mapToDouble(Employee::getSalary)
                .average()
                .orElse(0.0);
    }
}