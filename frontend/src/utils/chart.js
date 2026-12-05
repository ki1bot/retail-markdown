const colors = ["#0f766e", "#64748b", "#d97706", "#2563eb", "#be123c"];

export function makeChart(rows, labelKey, series) {
  return {
    labels: rows.map((row) => String(row[labelKey])),

    datasets: series.map(([key, label], index) => ({
      label,

      data: rows.map((row) => (row[key] === null ? null : Number(row[key]))),

      backgroundColor: colors[index % colors.length],

      borderColor: colors[index % colors.length],

      borderWidth: 2,

      borderRadius: 4,

      pointRadius: 3,

      pointHoverRadius: 5,

      tension: 0.2,

      fill: false,
    })),
  };
}

export function strategyChart(portfolio, field) {
  const weeks = [1, 2, 3, 4];

  return makeChart(
    weeks.map((week) => {
      const row = {
        week: `Minggu ${week}`,
      };

      portfolio.summary.forEach((strategy) => {
        const value = portfolio.weekly.find(
          (item) => item.week === week && item.strategy === strategy.strategy,
        );

        row[strategy.strategy] = value?.[field] ?? null;
      });

      return row;
    }),

    "week",

    portfolio.summary.map((item) => [item.strategy, item.label]),
  );
}

export function labelWeeks(rows) {
  return rows.map((row) => ({
    ...row,
    week_label: `Minggu ${row.week}`,
  }));
}
