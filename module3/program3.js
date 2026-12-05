db = db.getSiblingDB("ECommerceDB");

// Remove sample records from earlier runs
db.Products.deleteMany({
  sku: { $in: ["ELEC101", "APP101", "GROC101"] }
});

// Insert products from different categories
db.Products.insertMany([
  {
    sku: "ELEC101",
    title: "Smart TV",
    brand: "Samsung",
    category: "Electronics",
    base_price: 45000,
    inventory_count: 10,
    attributes: {
      warranty_period_months: 24,
      screen_size_inches: 55,
      voltage: 220
    }
  },
  {
    sku: "APP101",
    title: "Cotton Shirt",
    brand: "FashionCo",
    category: "Apparel",
    base_price: 1200,
    inventory_count: 50,
    attributes: {
      size: "L",
      material: "Cotton",
      color: "Blue"
    }
  },
  {
    sku: "GROC101",
    title: "Rice",
    brand: "FarmFresh",
    category: "Groceries",
    base_price: 60,
    inventory_count: 200,
    attributes: {
      weight_kg: 5,
      organic: true
    }
  }
]);

print("1. All products:");
printjson(db.Products.find().toArray());

// Create indexes
db.Products.createIndex({ category: 1, base_price: 1 });
db.Products.createIndex({ "attributes.$**": 1 });

print("2. Electronics with warranty >= 12 months:");
printjson(
  db.Products.find({
    "attributes.warranty_period_months": { $gte: 12 }
  }).toArray()
);

// Calculate inventory valuation by category
print("3. Inventory valuation by category:");

printjson(
  db.Products.aggregate([
    {
      $group: {
        _id: "$category",
        total_stock_value: {
          $sum: { $multiply: ["$base_price", "$inventory_count"] }
        },
        total_items: { $sum: "$inventory_count" },
        average_price: { $avg: "$base_price" }
      }
    },
    { $sort: { _id: 1 } }
  ]).toArray()
);
