Map<String, Decimal> prices = new Map<String, Decimal>{ 'Piccolo' => 450.00, 'Mezzo' => 1200.00,'Grande' => 2800.00};

System.debug(prices.get('Piccolo'));

prices.put('Grande Duo', 2800.00);

System.debug(prices.containsKey('Grande Duo'));

System.debug(prices.get('Piccolo'));
