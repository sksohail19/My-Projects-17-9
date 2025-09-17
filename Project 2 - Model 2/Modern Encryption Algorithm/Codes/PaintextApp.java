import java.math.BigInteger;
import java.util.*;
/*class Paintext{
    String text;
    byte[] hexacode;
    byte[] hexvalue;
    Paintext(String text){
        this.text = text;
        hexacode = text.getBytes();
        hexvalue = bytesToHex(hexacode);
        System.out.println(hexacode);
    }
    
}

class PaintextApp{
    public static void main(String args[]) throws Exception
    {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a Text");
        String text = sc.nextLine();
        Paintext pt = new Paintext(text);

    }
}*/

class PaintextApp{
    public static void main(String args[]) throws Exception
    {
        Scanner sc = new Scanner(System.in);
        System.out.println("Enter a Text");
        String text = sc.nextLine();
        byte[] Byte = text.getBytes();
        System.out.println(Byte);
    }
}