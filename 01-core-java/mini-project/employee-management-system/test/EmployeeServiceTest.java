import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class EmployeeServiceTest {

    @Test
    void shouldAddEmployee() {
        EmployeeService service = new EmployeeService();

        Employee employee =
            new Employee(1, "Rahul", "IT", 50000);

        service.addEmployee(employee);

        assertEquals(1, service.getAllEmployees().size());
    }

    @Test
    void shouldFindEmployee() {
        EmployeeService service = new EmployeeService();

        Employee employee =
            new Employee(1, "Rahul", "IT", 50000);

        service.addEmployee(employee);

        Employee result = service.findEmployee(1);

        assertEquals("Rahul", result.getName());
    }

    @Test
    void shouldReturnNullForMissingEmployee() {
        EmployeeService service = new EmployeeService();

        Employee result = service.findEmployee(100);

        assertNull(result);
    }

    @Test
    void shouldRejectDuplicateId() {
        EmployeeService service = new EmployeeService();

        service.addEmployee(
            new Employee(1, "Rahul", "IT", 50000)
        );

        assertThrows(IllegalArgumentException.class, () -> {
            service.addEmployee(
                new Employee(1, "Priya", "HR", 40000)
            );
        });
    }
}