public class Main {

    public static void main(String[] args)
            throws InterruptedException {

        BankAccount account = new BankAccount();

        Thread t1 = new Thread(
                () -> account.withdraw(700), "Person-1"
        );

        Thread t2 = new Thread(
                () -> account.withdraw(700), "Person-2"
        );

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        System.out.println(
                "Remaining balance: " + account.getBalance()
        );
    }
}