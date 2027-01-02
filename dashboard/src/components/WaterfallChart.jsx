import {
  BarChart,
  Bar,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const sampleData = [
  { name: "Starting Cost", change: 1000 },
  { name: "Compute Increase", change: 250 },
  { name: "Storage Savings", change: -100 },
  { name: "Database Increase", change: 150 },
];

export function prepareWaterfallData(data) {
  let runningTotal = 0;

  const rows = data.map((item) => {
    const previous = runningTotal;
    runningTotal += item.change;

    return {
      name: item.name,
      change: item.change,
      base: Math.min(previous, runningTotal),
      amount: Math.abs(item.change),
      total: runningTotal,
      color: item.change >= 0
        ? "#2563eb"
        : "#16a34a",
    };
  });

  rows.push({
    name: "Final Cost",
    change: runningTotal,
    base: 0,
    amount: runningTotal,
    total: runningTotal,
    color: "#64748b",
  });

  return rows;
}

export default function WaterfallChart({
  data = sampleData,
}) {
  const chartData = prepareWaterfallData(data);

  return (
    <section>
      <h2>Cloud Cost Waterfall</h2>
      <p>
        {data === sampleData
          ? "Simulated demonstration data"
          : "Cloud cost change analysis"}
      </p>

      <div style={{ width: "100%", height: 380 }}>
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip
              content={({ active, payload }) => {
                if (!active || !payload?.length) {
                  return null;
                }

                const row = payload[0].payload;

                return (
                  <div style={{
                    background: "white",
                    color: "#111827",
                    padding: 12,
                    border: "1px solid #ddd",
                  }}>
                    <strong>{row.name}</strong>
                    <p>Change: ${row.change}</p>
                    <p>Total: ${row.total}</p>
                  </div>
                );
              }}
            />

            <Bar
              dataKey="base"
              stackId="cost"
              fill="transparent"
              isAnimationActive={false}
            />

            <Bar
              dataKey="amount"
              stackId="cost"
              isAnimationActive={false}
            >
              {chartData.map((row, index) => (
                <Cell
                  key={index}
                  fill={row.color}
                />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}