import clsx from 'clsx'

const HORIZON_COLORS: Record<string, string> = {
  H1: 'bg-green-100 text-green-700 border-green-200',
  H2: 'bg-yellow-100 text-yellow-700 border-yellow-200',
  H3: 'bg-purple-100 text-purple-700 border-purple-200',
}

interface Props {
  horizon: string
}

export function HorizonBadge({ horizon }: Props) {
  return (
    <span
      className={clsx(
        'inline-flex items-center px-2 py-0.5 rounded-full text-xs font-semibold border',
        HORIZON_COLORS[horizon] ?? 'bg-gray-100 text-gray-600 border-gray-200'
      )}
    >
      {horizon}
    </span>
  )
}
