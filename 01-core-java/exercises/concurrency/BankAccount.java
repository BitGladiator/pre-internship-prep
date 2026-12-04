public class BankAccount {

    private int balance = 1000;

    public synchronized void withdraw(int amount) {

        if (balance >= amount) {

            balance = balance - amount;

            System.out.println(
                    Thread.currentThread().getName()
                    + " withdrew " + amount
            );

        } else {

            System.out.println(
                    Thread.currentThread().getName()
                    + " insufficient balance"
            );
        }
    }

    public int getBalance() {
        return balance;
    }
}