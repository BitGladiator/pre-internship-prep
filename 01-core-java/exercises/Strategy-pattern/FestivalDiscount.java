public class FestivalDiscount implements DiscountStrategy {

    @Override
    public double calculateDiscount(double amount) {
        return 500;
    }
}