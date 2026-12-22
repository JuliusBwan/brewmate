


/**
    provides pricing calculations for Brewmate products.

    supports VAT calculations using either a custom or standard VAT price
    and calculates the total price including VAT.
    Uses method overloading to provide multiple ways to calculate VAT.
 */
public with sharing class Pricing {

    private static final Decimal STANDARD_VAT = 0.20;

    private static final Decimal DEPOSIT_RATE = 0.25;

    /** 
        Calculates VAT using the supplied VAT rate.

        Rounds the calculated VAT amount to two decimal places using
        half-up rounding.

        @param price The original price excluding VAT.
        @param vatRate The VAT rate expressed as a decimal (e.g. 0.20 for 20%).
        @return The calculated VAT amount rounded to two decimal places.
     */
    public static Decimal calculateVat(Decimal price, Decimal vatRate){
        return (price * vatRate).setScale(2, RoundingMode.HALF_UP);
    }

    /** 
        Calculates VAT using the standard rate of 20%.

        Delegates the calculation to the overloaded calculateVat method.

        @param price the original price excluding VAT
        @return The calculated VAT amount rounded to two decimal places.
    */
    public static Decimal calculateVat(Decimal price) {
        return calculateVat(price, STANDARD_VAT);
    }

    /**
        Calcultate the total price including VAT.

        Adds the calculated VAT amount to the original price.

        @param price The original price excluding VAT.
        @param vatRate The VAT rate expressed as a decimal (e.g 0.20 for 20%).
        @return The total price including VAT.
     */
    public static Decimal calculateTotal(Decimal price, Decimal vatRate){
        return price + calculateVat(price, vatRate);
    }

    /**
        Calculates the deposit on VAT_inclusive total 
        using a custom deposit percentage

        @param price The price of the product.
        @param depositRate The percentage to pay upfront on machines (e.g. 0.25 for 25%).
        @return The amount of the deposit
     */
    public static Decimal calculateDeposit(Decimal price, Decimal depositRate){
        return depositRate * calculateTotal(price, STANDARD_VAT);
    }

    /**
        Calculates the deposit on VAT-inclusive total 
        using the standard deposit rate (e.g. 0.25 for 25%).

        @param price The price of the machine VAT-inclusive
        @return The amount of the deposit
     */
    public static Decimal calculateDeposit(Decimal price){
        return calculateDeposit(price, DEPOSIT_RATE);
    }
}