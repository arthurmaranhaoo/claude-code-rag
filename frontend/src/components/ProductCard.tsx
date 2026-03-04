import { Product } from '../types/product'
import { HorizonBadge } from './HorizonBadge'
import { User, ChevronRight, Building2, Target } from 'lucide-react'

interface Props {
  product: Product
  onClick: () => void
}

export function ProductCard({ product, onClick }: Props) {
  return (
    <div
      onClick={onClick}
      className="bg-white rounded-xl border border-gray-200 p-5 hover:border-brand-400 hover:shadow-md transition-all duration-200 cursor-pointer group flex flex-col gap-4"
    >
      {/* Header */}
      <div className="flex items-start justify-between gap-3">
        <div className="flex-1 min-w-0">
          <h3 className="font-semibold text-gray-900 text-base group-hover:text-brand-600 transition-colors truncate">
            {product.name}
          </h3>
          <div className="flex items-center gap-1.5 mt-1">
            <Building2 className="w-3.5 h-3.5 text-gray-400 flex-shrink-0" />
            <span className="text-xs text-gray-500 truncate">{product.bu}</span>
          </div>
        </div>
        <ChevronRight className="w-4 h-4 text-gray-400 group-hover:text-brand-500 flex-shrink-0 mt-0.5 transition-colors" />
      </div>

      {/* Tags */}
      <div className="flex flex-wrap gap-1.5">
        {product.horizons.map((h) => (
          <HorizonBadge key={h} horizon={h} />
        ))}
        {product.markets.slice(0, 3).map((m) => (
          <span key={m} className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-blue-50 text-blue-700 border border-blue-100">
            {m}
          </span>
        ))}
        {product.markets.length > 3 && (
          <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-500">
            +{product.markets.length - 3}
          </span>
        )}
      </div>

      {/* Description */}
      <p className="text-sm text-gray-600 line-clamp-2 flex-1">{product.brief_description}</p>

      {/* Segments */}
      {product.market_segments.length > 0 && (
        <div className="flex items-start gap-2">
          <Target className="w-3.5 h-3.5 text-gray-400 flex-shrink-0 mt-0.5" />
          <p className="text-xs text-gray-500 line-clamp-1">
            {product.market_segments.join(' · ')}
          </p>
        </div>
      )}

      {/* Footer */}
      <div className="flex items-center gap-2 pt-2 border-t border-gray-100">
        <div className="w-6 h-6 rounded-full bg-brand-100 flex items-center justify-center flex-shrink-0">
          <User className="w-3.5 h-3.5 text-brand-600" />
        </div>
        <span className="text-xs text-gray-600 truncate">{product.responsible}</span>
      </div>
    </div>
  )
}
