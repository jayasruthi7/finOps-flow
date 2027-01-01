import { useEffect, useState } from "react";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend
} from "recharts";

import "./App.css";

function App() {

  const [data, setData] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {

    fetch("http://127.0.0.1:8000/api/unit-economics")

      .then(response => {

        if (!response.ok) {
          throw new Error("API connection failed");
        }

        return response.json();

      })

      .then(result => {

        setData(
          result.data.map(row => ({

            ...row,

            total_cloud_cost:
              Number(row.total_cloud_cost),

            cost_per_active_user:
              row.cost_per_active_user == null
                ? null
                : Number(row.cost_per_active_user),

            cost_per_premium_user:
              row.cost_per_premium_user == null
                ? null
                : Number(row.cost_per_premium_user)

          }))
        );

      })

      .catch(err => setError(err.message))

      .finally(() => setLoading(false));

  }, []);

  const totalCost = data.reduce(
    (sum, row) => sum + row.total_cloud_cost,
    0
  );

  const totalRecords = data.reduce(
    (sum, row) =>
      sum + Number(row.total_billing_records),
    0
  );

  const totalUsers = data.reduce(
    (sum, row) =>
      sum + Number(row.daily_active_users),
    0
  );

  const costPerUser =
    totalUsers > 0
      ? totalCost / totalUsers
      : null;

  const money = (value, digits = 2) =>

    value == null
      ? "N/A"
      : "$" + Number(value).toLocaleString(
          "en-US",
          {
            minimumFractionDigits: digits,
            maximumFractionDigits: digits
          }
        );

  if (loading) {
    return <p>Loading financial data...</p>;
  }

  if (error) {
    return <p>{error}</p>;
  }

  if (!data.length) {
    return <p>No billing records available.</p>;
  }

  if (data.some(row => row.billing_currency !== "USD")) {
    return <p>This prototype supports USD only.</p>;
  }

  return (

    <main>

      <header>

        <h1>FinOpsFlow</h1>

        <p>
          Cloud Cost Intelligence &
          Unit Economics
        </p>

        <small>
          Data Source: DuckDB dbt View
        </small>

      </header>

      <section className="kpis">

        <article>

          <p>Total Cloud Cost</p>

          <h2>{money(totalCost)}</h2>

        </article>

        <article>

          <p>Billing Records</p>

          <h2>
            {totalRecords.toLocaleString("en-US")}
          </h2>

        </article>

        <article>

          <p>Cost per Active User-Day</p>

          <h2>{money(costPerUser, 6)}</h2>

        </article>

      </section>

      <section className="chart">

        <h3>Daily Cloud Expenditure</h3>

        <ResponsiveContainer
          width="100%"
          height={300}
        >

          <BarChart data={data}>

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="billing_date" />

            <YAxis />

            <Tooltip
              formatter={value => money(value)}
            />

            <Bar
              dataKey="total_cloud_cost"
              name="Cloud Cost"
              fill="#2563eb"
            />

          </BarChart>

        </ResponsiveContainer>

      </section>

      <section className="chart">

        <h3>Daily Unit Economics</h3>

        <ResponsiveContainer
          width="100%"
          height={300}
        >

          <LineChart data={data}>

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="billing_date" />

            <YAxis />

            <Tooltip
              formatter={value => money(value, 6)}
            />

            <Legend />

            <Line
              dataKey="cost_per_active_user"
              name="Active User"
              stroke="#2563eb"
              strokeWidth={3}
            />

            <Line
              dataKey="cost_per_premium_user"
              name="Premium User"
              stroke="#14b8a6"
              strokeWidth={3}
            />

          </LineChart>

        </ResponsiveContainer>

      </section>

      <footer>

        FinOpsFlow | Simulated cloud billing data

      </footer>

    </main>

  );

}

export default App;