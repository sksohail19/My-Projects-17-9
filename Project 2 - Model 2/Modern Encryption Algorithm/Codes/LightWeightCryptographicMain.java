import java.util.Scanner;

public class LightWeightCryptographicMain {
    public static void main(String[] args) {
        HexConverter hexConverter = new HexConverter();
        hexConverter.convertTextToHex();
    }
}

class HexConverter {
    private Scanner scanner;
    int[] hexArray;
    String plaintext;
    public HexConverter() {
        scanner = new Scanner(System.in);
        System.out.println("Enter a text:");
        plaintext = scanner.nextLine();
        hexArray = toHexIntArray(plaintext);
    }

    public void convertTextToHex() {

        System.out.println("Plaintext: " + plaintext);
        System.out.println("Hexadecimal array: ");
        for (int value : hexArray) {
            System.out.print(Integer.toHexString(value).toUpperCase() + " "); // Convert int to hexadecimal without "0x" prefix
        }
        
    }

    private int[] toHexIntArray(String plaintext) {
        byte[] bytes = plaintext.getBytes();
        int[] hexArray = new int[bytes.length];

        for (int i = 0; i < bytes.length; i++) {
            hexArray[i] = bytes[i] & 0xFF; // Convert byte to unsigned int
        }

        return hexArray;
    }
}
