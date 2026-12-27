// Made-up price list. Swap this step for a Google Sheet.
return [['CUP-WHT', 'White mug', 2500, 120], ['CUP-BLK', 'Black mug', 2800, 40], ['TEE-S', 'T-shirt, small', 6500, 25], ['TEE-L', 'T-shirt, large', 6500, 60],
  ['CAP-NVY', 'Navy face cap', 4000, 15], ['BAG-TOT', 'Canvas tote bag', 5200, 80], ['PEN-MTL', 'Metal pen', 900, 300], ['NOTE-A5', 'A5 notebook', 1800, 90]]
  .map(([code, name, price, stock]) => ({ json: { code, name, price, stock } }));
