import { formatShortDate } from "./format";

export const chartColors = {
  green: "#16803d",
  blue: "#3975c6",
  gray: "#94a3b8",
  amber: "#d69b32",
  red: "#dc6363",
  purple: "#8b74bc",
};

const palette = [
  chartColors.green,
  chartColors.blue,
  chartColors.amber,
  chartColors.gray,
  chartColors.purple,
  chartColors.red,
];

function numericValue(value) {
  if (value === null || value === undefined) {
    return null;
  }

  const number = Number(value);

  return Number.isFinite(number) ? number : null;
}

export function makeChart(rows, labelKey, series) {
  return {
    labels: rows.map((row) => String(row[labelKey])),

    datasets: series.map(([key, label, customColor], index) => {
      const color = customColor || palette[index % palette.length];

      return {
        label,
        data: rows.map((row) => numericValue(row[key])),
        backgroundColor: color,
        borderColor: color,
        borderWidth: 2,
        borderRadius: 4,
        pointRadius: 2,
        pointHoverRadius: 5,
        pointBorderWidth: 1,
        tension: 0.2,
        fill: false,
        maxBarThickness: 48,
      };
    }),
  };
}

export function chartSpec(title, rows, labelKey, series, options = {}) {
  return {
    title,
    data: makeChart(rows, labelKey, series),
    ...options,
  };
}

export function labelWeeks(rows) {
  return rows.map((row) => ({
    ...row,
    week_label: `Minggu ${row.week}`,
  }));
}

export function labelDates(rows) {
  return rows.map((row) => ({
    ...row,
    date_label: formatShortDate(row.week),
  }));
}

export function strategyChart(portfolio, field) {
  const weeks = [...new Set(portfolio.weekly.map((row) => row.week))].sort(
    (a, b) => a - b,
  );

  const colors = {
    current: chartColors.gray,
    max_discount: chartColors.amber,
    profit_only: chartColors.blue,
    dynamic: chartColors.green,
  };

  const rows = weeks.map((week) => {
    const row = {
      week: `Minggu ${week}`,
    };

    portfolio.summary.forEach((strategy) => {
      const item = portfolio.weekly.find(
        (value) => value.week === week && value.strategy === strategy.strategy,
      );

      row[strategy.strategy] = item?.[field] ?? null;
    });

    return row;
  });

  return makeChart(
    rows,
    "week",
    portfolio.summary.map((item) => [
      item.strategy,
      item.label,
      colors[item.strategy],
    ]),
  );
}
