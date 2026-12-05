db = db.getSiblingDB("AssetDB");

db.Portfolios.deleteMany({
  client_id: { $in: ["CLIENT001", "CLIENT002"] }
});
db.LedgerLogs.deleteMany({ transaction_id: "TXN001" });

db.Portfolios.insertMany([
  {
    client_id: "CLIENT001",
    name: "Alice",
    cash_balance: 10000,
    holdings: [{ asset: "STOCK_A", quantity: 100 }]
  },
  {
    client_id: "CLIENT002",
    name: "Bob",
    cash_balance: 5000,
    holdings: [{ asset: "STOCK_B", quantity: 50 }]
  }
]);

print("Before transaction:");
printjson(db.Portfolios.find().sort({ client_id: 1 }).toArray());

const session = db.getMongo().startSession();
const sdb = session.getDatabase("AssetDB");

try {
  session.startTransaction();

  const sender = sdb.Portfolios.updateOne(
    { client_id: "CLIENT001", cash_balance: { $gte: 1000 } },
    {
      $inc: { cash_balance: -1000 },
      $push: { holdings: { asset: "STOCK_B", quantity: 10 } }
    }
  );

  if (sender.matchedCount !== 1) {
    throw new Error("Sender not found or insufficient funds");
  }

  const receiver = sdb.Portfolios.updateOne(
    { client_id: "CLIENT002" },
    {
      $inc: { cash_balance: 1000 },
      $push: { holdings: { asset: "STOCK_A", quantity: 10 } }
    }
  );

  if (receiver.matchedCount !== 1) {
    throw new Error("Receiver not found");
  }

  sdb.LedgerLogs.insertOne({
    transaction_id: "TXN001",
    from: "CLIENT001",
    to: "CLIENT002",
    amount: 1000,
    status: "COMPLETED",
    timestamp: new Date()
  });

  session.commitTransaction();
  print("Transaction committed.");
} catch (e) {
  session.abortTransaction();
  print("Transaction aborted: " + e.message);
} finally {
  session.endSession();
}

print("After transaction:");
printjson(db.Portfolios.find().sort({ client_id: 1 }).toArray());

print("Audit log:");
printjson(db.LedgerLogs.find().toArray());
