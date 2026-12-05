db = db.getSiblingDB("LibraryDB");

db.Books.insertMany([
  { book_id: 1, title: "Wings of Fire", author: "A.P.J. Abdul Kalam" },
  { book_id: 2, title: "The Guide", author: "R.K. Narayan" },
  { book_id: 3, title: "Discovery of India", author: "Jawaharlal Nehru" }
]);

print("Books inserted:");
printjson(db.Books.find().toArray());

db.Books.updateOne(
  { book_id: 1 },
  { $set: { author: "Dr. A.P.J. Abdul Kalam" } }
);

print("After updating author:");
printjson(db.Books.findOne({ book_id: 1 }));

db.Books.deleteOne({ book_id: 3 });

print("After deleting selected book:");
printjson(db.Books.find().toArray());
