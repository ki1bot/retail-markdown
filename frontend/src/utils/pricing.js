const EPS = 1e-8;

export function currentDiscount(product) {
  if (!product || product.ref <= 0) {
    return 0;
  }

  return Math.max(0, (1 - product.price / product.ref) * 100);
}

export function priceLevels(product, cap = 80) {
  if (!product) {
    return [];
  }

  const { ref, price, cost, low, high } = product;

  const floor = Math.max(cost, low, Math.min(price, ref * (1 - cap / 100)));

  const discounts = Array.from(
    { length: Math.floor(cap / 5) + 1 },
    (_, index) => index * 5,
  );

  discounts.push(cap);

  const prices = [
    price,
    ...discounts.map(
      (discount) => Math.round(ref * (1 - discount / 100) * 100) / 100,
    ),
  ];

  return [...new Set(prices)]
    .filter(
      (value) => value >= floor - EPS && value <= Math.min(price, high) + EPS,
    )
    .sort((a, b) => b - a);
}

export function allowedDiscount(product, cap = 80) {
  const levels = priceLevels(product, cap);

  if (!product || levels.length === 0) {
    return 0;
  }

  const minimumPrice = levels.at(-1);

  return (1 - minimumPrice / product.ref) * 100;
}

export function availableMarkdown(product) {
  return Math.max(0, allowedDiscount(product) - currentDiscount(product));
}

export function sortProducts(products) {
  return [...products].sort(
    (a, b) =>
      availableMarkdown(b) - availableMarkdown(a) ||
      b.stock - a.stock ||
      a.sku.localeCompare(b.sku),
  );
}
