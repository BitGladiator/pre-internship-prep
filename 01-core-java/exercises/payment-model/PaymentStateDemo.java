
public class PaymentStateDemo {
    sealed interface PaymentState
        permits PaymentInitiated,
                PaymentSuccess,
                PaymentFailed {
    }

    record PaymentInitiated(
        String transactionId
    ) implements PaymentState {
    }


    record PaymentSuccess(
        String transactionId,
        double amount
    ) implements PaymentState {
    }

  
    record PaymentFailed(
        String transactionId,
        String reason
    ) implements PaymentState {
    }

   
    enum PaymentMethod {

        UPI(0.0),
        CREDIT_CARD(2.0),
        DEBIT_CARD(1.0);

        private final double feePercentage;

        PaymentMethod(double feePercentage) {
            this.feePercentage = feePercentage;
        }

        public double calculateFee(double amount) {
            return amount * feePercentage / 100;
        }
    }

    
    static String processPayment(PaymentState state) {

        return switch (state) {

            case PaymentInitiated p ->
                "Payment initiated. ID: " +
                p.transactionId();

            case PaymentSuccess p ->
                "Payment successful. Amount: " +
                p.amount();

            case PaymentFailed p ->
                "Payment failed. Reason: " +
                p.reason();
        };
    }

  
    public static void main(String[] args) {

        PaymentState initiated =
            new PaymentInitiated("TXN101");

        PaymentState success =
            new PaymentSuccess("TXN102", 5000);

        PaymentState failed =
            new PaymentFailed(
                "TXN103",
                "Insufficient balance"
            );

        System.out.println(
            processPayment(initiated)
        );

        System.out.println(
            processPayment(success)
        );

        System.out.println(
            processPayment(failed)
        );

        System.out.println("\n=== Payment Fees ===");

        double amount = 5000;

        for (PaymentMethod method : PaymentMethod.values()) {

            System.out.println(
                method + " Fee: " +
                method.calculateFee(amount)
            );
        }
    }
}
