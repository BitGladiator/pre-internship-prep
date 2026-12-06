public class Main {

    public static void main(String[] args) {

        EmployeeService service = new EmployeeService();


        service.addEmployee(
                new Employee(1, "Rahul", "IT", 50000)
        );

        service.addEmployee(
                new Employee(2, "Priya", "HR", 40000)
        );

        service.addEmployee(
                new Employee(3, "Aman", "IT", 60000)
        );

      
        System.out.println("ALL EMPLOYEES");

        service.getAllEmployees().forEach(System.out::println);

        
        System.out.println("\nSEARCH EMPLOYEE");

        Employee employee = service.findEmployee(2);

        if (employee != null) {
            System.out.println(employee);
        } else {
            System.out.println("Employee not found");
        }

      
        System.out.println("\nIT DEPARTMENT");

        service.findByDepartment("IT")
                .forEach(System.out::println);

       
        System.out.println("\nAVERAGE SALARY");

        System.out.println(service.averageSalary());

     
        System.out.println("\nDELETE EMPLOYEE");

        System.out.println(service.deleteEmployee(3));

        System.out.println("\nUPDATED EMPLOYEE LIST");

        service.getAllEmployees().forEach(System.out::println);
    }
}