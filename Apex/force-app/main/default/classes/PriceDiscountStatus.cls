/**
    Stores and displays the final price and dscount
    approval status.
 */
public with sharing class PriceDiscountStatus {
    /** price property, public so other classes can read it, and private so they can't set it */
    public Decimal price {get; private set; } 

    /** public status property so other classes can read it, and private so they can't set it */
    public String status {get; private set; } 

    /** 
        Constructor: initialises the price and approval status
        @param price The final price of the order
        @param status The discount approval status
     */
    public PriceDiscountStatus(Decimal price, String status) {
        this.price = price;
        this.status = status;
    }

    /**
        Displays the final price and its 
        approval status
     */
    public void displayPriceAndStatus(){
        System.debug('Final Price: £' + price);
        System.debug('Discount Status: ' + status);
    }
}