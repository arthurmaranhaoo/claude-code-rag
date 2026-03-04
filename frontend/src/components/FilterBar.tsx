import { Filters } from '../types/product'
import { Search, X } from 'lucide-react'
import clsx from 'clsx'

interface ActiveFilters {
  search: string
  bu: string
  market: string
  horizon: string
}

interface Props {
  filters: Filters
  active: ActiveFilters
  onChange: (key: keyof ActiveFilters, value: string) => void
  onClear: () => void
}

const HORIZONS = ['H1', 'H2', 'H3']

export function FilterBar({ filters, active, onChange, onClear }: Props) {
  const hasActiveFilters = active.search || active.bu || active.market || active.horizon

  return (
    <div className="flex flex-col gap-3">
      {/* Search */}
      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
        <input
          type="text"
          placeholder="Buscar produto, tag ou mercado..."
          value={active.search}
          onChange={(e) => onChange('search', e.target.value)}
          className="w-full pl-9 pr-4 py-2.5 text-sm bg-white border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-brand-400 focus:border-transparent placeholder:text-gray-400 transition-shadow"
        />
        {active.search && (
          <button
            onClick={() => onChange('search', '')}
            className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600"
          >
            <X className="w-4 h-4" />
          </button>
        )}
      </div>

      {/* Selects */}
      <div className="flex flex-wrap gap-2 items-center">
        <select
          value={active.bu}
          onChange={(e) => onChange('bu', e.target.value)}
          className="text-sm border border-gray-200 rounded-lg px-3 py-2 bg-white focus:outline-none focus:ring-2 focus:ring-brand-400 focus:border-transparent text-gray-700 cursor-pointer"
        >
          <option value="">Todas as BUs</option>
          {filters.bus.map((bu) => (
            <option key={bu} value={bu}>{bu}</option>
          ))}
        </select>

        <select
          value={active.market}
          onChange={(e) => onChange('market', e.target.value)}
          className="text-sm border border-gray-200 rounded-lg px-3 py-2 bg-white focus:outline-none focus:ring-2 focus:ring-brand-400 focus:border-transparent text-gray-700 cursor-pointer"
        >
          <option value="">Todos os Mercados</option>
          {filters.markets.map((m) => (
            <option key={m} value={m}>{m}</option>
          ))}
        </select>

        <div className="flex gap-1.5">
          {HORIZONS.map((h) => (
            <button
              key={h}
              onClick={() => onChange('horizon', active.horizon === h ? '' : h)}
              className={clsx(
                'px-3 py-1.5 rounded-lg text-xs font-semibold border transition-all',
                active.horizon === h
                  ? h === 'H1' ? 'bg-green-500 text-white border-green-500'
                    : h === 'H2' ? 'bg-yellow-500 text-white border-yellow-500'
                    : 'bg-purple-500 text-white border-purple-500'
                  : 'bg-white text-gray-600 border-gray-200 hover:border-gray-400'
              )}
            >
              {h}
            </button>
          ))}
        </div>

        {hasActiveFilters && (
          <button
            onClick={onClear}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs text-gray-500 hover:text-gray-700 hover:bg-gray-100 rounded-lg transition-colors"
          >
            <X className="w-3.5 h-3.5" />
            Limpar filtros
          </button>
        )}
      </div>
    </div>
  )
}
