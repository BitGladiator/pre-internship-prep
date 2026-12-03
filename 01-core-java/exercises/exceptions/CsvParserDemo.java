import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class CsvParserDemo {

    public static Employee parseLine(String line)
            throws InvalidCsvRowException {

        String[] values = line.split(",", -1);

        if (values.length != 3) {
            throw new InvalidCsvRowException(
                    "Expected 3 columns"
            );
        }

        String name = values[0].trim();
        String ageText = values[1].trim();
        String email = values[2].trim();

        if (name.isEmpty()) {
            throw new InvalidCsvRowException(
                    "Name cannot be empty"
            );
        }

        if (email.isEmpty() || !email.contains("@")) {
            throw new InvalidCsvRowException(
                    "Invalid email"
            );
        }

        int age;

        try {
            age = Integer.parseInt(ageText);
        } catch (NumberFormatException e) {
            throw new InvalidCsvRowException(
                    "Age must be a valid number"
            );
        }

        if (age <= 0) {
            throw new InvalidCsvRowException(
                    "Age must be greater than zero"
            );
        }

        return new Employee(name, age, email);
    }

    public static void main(String[] args) {

        try (BufferedReader reader =
                     new BufferedReader(
                             new FileReader("employees.csv"))) {

            String line;
            int lineNumber = 0;

            while ((line = reader.readLine()) != null) {

                lineNumber++;

                if (lineNumber == 1) {
                    continue;
                }

                try {
                    Employee employee = parseLine(line);
                    System.out.println("VALID: " + employee);

                } catch (InvalidCsvRowException e) {
                    System.out.println(
                            "INVALID ROW " + lineNumber
                                    + ": " + e.getMessage()
                    );
                }
            }

        } catch (IOException e) {
            System.out.println(
                    "Could not read CSV: " + e.getMessage()
            );
        }
    }
}