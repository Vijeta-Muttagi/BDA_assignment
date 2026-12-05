db = db.getSiblingDB("IoTDB");

db.Telemetry.deleteMany({ device_id: { $in: ["SENSOR01", "SENSOR02"] } });

const now = new Date();

const readings = [];

for (let i = 0; i < 10; i++) {
  readings.push({
    timestamp: new Date(now.getTime() - i * 60000),
    temperature: 25 + i,
    vibration: 2 + i * 0.1,
    voltage: 220 + i
  });
}

db.Telemetry.updateOne(
  { device_id: "SENSOR01" },
  {
    $setOnInsert: {
      device_id: "SENSOR01",
      start_time: new Date(
        Math.floor(now.getTime() / 3600000) * 3600000
      )
    },
    $push: { readings: { $each: readings } },
    $inc: { reading_count: readings.length }
  },
  { upsert: true }
);

db.Telemetry.createIndex({ device_id: 1, start_time: -1 });

print("1. Sensor telemetry bucket:");
printjson(db.Telemetry.find({ device_id: "SENSOR01" }).toArray());

print("2. Temperature analytics:");

printjson(
  db.Telemetry.aggregate([
    { $match: { device_id: "SENSOR01" } },
    { $unwind: "$readings" },
    {
      $group: {
        _id: "$device_id",
        average_temperature: { $avg: "$readings.temperature" },
        maximum_temperature: { $max: "$readings.temperature" },
        minimum_temperature: { $min: "$readings.temperature" },
        total_readings: { $sum: 1 }
      }
    }
  ]).toArray()
);
