
/**
    Sets the policy to follow when applying discounts
 */
public with sharing class DiscountPolicy {
    private static final Decimal MAX_TOTAL_DISCOUNT = 0.20;
    private static final Decimal APPROVAL_THRESHOLD = 0.10;

    /**
        Calculates discount basing on voulme purchased
        Automatic tiered discount. Most generous tier first — order matters
        @param quantity The amount of machines purchased (determines discount)
        @return The discount applied as a percentage (e.g. 20% as 0.20)
     */
    public static Decimal volumeDiscount(Integer quantity) {
        if (quantity == Null || quantity < 1) { return Null; }
        if (quantity >= 25){ return 0.15;}
        if (quantity >= 10){ return 0.10; }
        if (quantity >= 5){ return 0.05; }
        return Null;
    }

    /**
        Determines whether extra discount is approved or not and what happens after
        Apply the policy. Returns (final_discount, status) — never a silent surprise.
        @param quantity The amount of machines purchased
        @param extraDiscount The extra discount given to the buyer
        @return final discount applied to the sale as a percent (e.g. 20% as 0.20)
     */
    public static Decimal evaluateDiscount(Integer quantity, Decimal extraDiscount) {
        if (quantity == Null || quantity < 1) { return Null; }
        if (extraDiscount == Null || extraDiscount < 0) { return Null; }

        Decimal total = volumeDiscount(quantity) + extraDiscount;

        if (total > MAX_TOTAL_DISCOUNT) { return MAX_TOTAL_DISCOUNT; }
        return total;
    }

    /**
        Determines status response based upon final discount percentage
        @param finalDiscount The final discount applied
        @return The status after applying the discount
     */
    public static String statusResponse(Decimal finalDiscount) {
        if (finalDiscount == Null) { return 'Rejected: Invalid discount!'; }
        if (finalDiscount >= APPROVAL_THRESHOLD && finalDiscount <= MAX_TOTAL_DISCOUNT) { return 'Pending Priya approval!'; }
        return 'Auto-approved!';
    }

    /**
        Apply discount to pre-VAT amount
        calculate VAT
        apply rounding
        @param quantity The amount of items purchased
        @param unitPrice The cost of purchasing items
        @param extraDiscount The percentage of extra discount applied (e.g. 0.20 as 20%)
        @return The final price for each order and its status
     */
    public static PriceDiscountStatus priceOrder(Integer quantity, Decimal unitPrice, Decimal extraDiscount){
        Decimal preVatDiscount = evaluateDiscount(quantity, extraDiscount);
        String status = statusResponse(preVatDiscount);
        Decimal amountAfterPreVatDiscount = unitPrice - (unitPrice * preVatDiscount);
        Decimal calculatedVat = Pricing.calculateVat(amountAfterPreVatDiscount);
        Decimal finalPrice = (calculatedVat + amountAfterPreVatDiscount).setScale(2, RoundingMode.HALF_UP);

        return new PriceDiscountStatus(finalPrice,status);
    }
}