export function formatNumber(value, digits = 0) {
  if (
    value === null ||
    value === undefined ||
    !Number.isFinite(Number(value))
  ) {
    return "—";
  }

  return new Intl.NumberFormat("id-ID", {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  }).format(Number(value));
}

export function formatPercent(value, digits = 2) {
  const formatted = formatNumber(value, digits);

  return formatted === "—" ? formatted : `${formatted}%`;
}

export function formatDate(value) {
  if (!value) {
    return "—";
  }

  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return "—";
  }

  return new Intl.DateTimeFormat("id-ID", {
    day: "numeric",
    month: "short",
    year: "numeric",
    timeZone: "Asia/Jakarta",
  }).format(date);
}

export function formatShortDate(value) {
  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return String(value);
  }

  return new Intl.DateTimeFormat("id-ID", {
    day: "numeric",
    month: "short",
    timeZone: "Asia/Jakarta",
  }).format(date);
}

export function formatCompact(value) {
  if (value === null || !Number.isFinite(Number(value))) {
    return "—";
  }

  const number = Number(value);

  if (Math.abs(number) >= 1000000) {
    return `${formatNumber(number / 1000000, 1)} jt`;
  }

  if (Math.abs(number) >= 1000) {
    return `${formatNumber(number / 1000, 1)} rb`;
  }

  return new Intl.NumberFormat("id-ID", {
    maximumFractionDigits: 4,
  }).format(number);
}
