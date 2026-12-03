import java.util.*;

public class Main {

    public static void main(String[] args) {

        List<Order> orders = List.of(
                new Order("Rahul", "Electronics", 25000),
                new Order("Priya", "Clothing", 3000),
                new Order("Rahul", "Books", 1500),
                new Order("Aman", "Electronics", 18000),
                new Order("Neha", "Clothing", 2500)
        );

        System.out.println("REVENUE BY CATEGORY");
        System.out.println(OrderAnalytics.revenueByCategory(orders));

        System.out.println("\nREVENUE BY CUSTOMER");
        System.out.println(OrderAnalytics.revenueByCustomer(orders));

        System.out.println("\nTOP 3 CUSTOMERS");
        OrderAnalytics.topCustomers(orders);
    }
}