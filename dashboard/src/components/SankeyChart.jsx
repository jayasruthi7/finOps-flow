import {
  Sankey,
  ResponsiveContainer,
  Tooltip,
} from "recharts";

const sampleData = {
  nodes: [
    { name: "Total Cloud Cost" },
    { name: "AWS" },
    { name: "Azure" },
    { name: "AWS Compute" },
    { name: "AWS Storage" },
    { name: "Azure Compute" },
    { name: "Azure Storage" },
  ],
  links: [
    { source: 0, target: 1, value: 600 },
    { source: 0, target: 2, value: 400 },
    { source: 1, target: 3, value: 350 },
    { source: 1, target: 4, value: 250 },
    { source: 2, target: 5, value: 250 },
    { source: 2, target: 6, value: 150 },
  ],
};

export default function SankeyChart({
  data = sampleData,
}) {
  return (
    <section>
      <h2>Cloud Cost Allocation</h2>
      <p>
        {data === sampleData
          ? "Simulated demonstration data"
          : "Cloud cost allocation data"}
      </p>

      <div style={{ width: "100%", height: 380 }}>
        <ResponsiveContainer width="100%" height="100%">
          <Sankey
            data={data}
            nodePadding={35}
            nodeWidth={18}
            margin={{
              top: 20,
              right: 100,
              bottom: 20,
              left: 100,
            }}
            link={{
              stroke: "#60a5fa",
              strokeOpacity: 0.35,
            }}
          >
            <Tooltip />
          </Sankey>
        </ResponsiveContainer>
      </div>
    </section>
  );
}