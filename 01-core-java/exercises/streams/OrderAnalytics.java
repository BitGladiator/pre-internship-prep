import java.util.*;
import java.util.stream.Collectors;

public class OrderAnalytics {

    public static Map<String, Double> revenueByCategory(List<Order> orders) {

        return orders.stream()
                .collect(Collectors.groupingBy(
                        Order::getCategory,
                        Collectors.summingDouble(Order::getAmount)
                ));
    }

   
    public static Map<String, Double> revenueByCustomer(List<Order> orders) {

        return orders.stream()
                .collect(Collectors.groupingBy(
                        Order::getCustomer,
                        Collectors.summingDouble(Order::getAmount)
                ));
    }


    public static void topCustomers(List<Order> orders) {

        revenueByCustomer(orders)
                .entrySet()
                .stream()
                .sorted((a, b) -> Double.compare(b.getValue(), a.getValue()))
                .limit(3)
                .forEach(System.out::println);
    }
}