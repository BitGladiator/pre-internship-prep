import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;


class Employee {
    int id;
    String name;
    int age;
    double salary;

    Employee(int id, String name, int age, double salary) {
        this.id = id;
        this.name = name;
        this.age = age;
        this.salary = salary;
    }

    @Override
    public String toString() {
        return "Employee{id=" + id
            + ", name='" + name + '\''
            + ", age=" + age
            + ", salary=" + salary
            + '}';
    }
}

public class EmployeeComparatorDemo {

    public static void main(String[] args) {
        List<Employee> employees = new ArrayList<>();

        employees.add(new Employee(1, "Rahul", 25, 40000));
        employees.add(new Employee(2, "Priya", 23, 50000));
        employees.add(new Employee(3, "Aman", 25, 60000));
        employees.add(new Employee(4, "Neha", 23, 45000));
        employees.add(new Employee(5, "Arjun", 25, 40000));

        Comparator<Employee> employeeComparator =
            Comparator.comparingInt((Employee e) -> e.age)
                .thenComparing(
                    Comparator.comparingDouble(
                        (Employee e) -> e.salary
                    ).reversed()
                )
                .thenComparing(e -> e.name);

        employees.sort(employeeComparator);

        System.out.println("Employees sorted by age, salary, and name:");
        for (Employee employee : employees) {
            System.out.println(employee);
        }
    }
}
