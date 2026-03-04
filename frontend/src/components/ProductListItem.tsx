import { Product } from '../types/product'
import { HorizonBadge } from './HorizonBadge'
import { User, Building2, ChevronRight } from 'lucide-react'

interface Props {
  product: Product
  onClick: () => void
}

export function ProductListItem({ product, onClick }: Props) {
  return (
    <div
      onClick={onClick}
      className="bg-white border border-gray-200 rounded-xl px-5 py-4 hover:border-brand-400 hover:shadow-sm transition-all duration-200 cursor-pointer group flex items-center gap-4"
    >
      {/* Name + BU */}
      <div className="w-56 flex-shrink-0">
        <p className="font-semibold text-gray-900 text-sm group-hover:text-brand-600 transition-colors truncate">
          {product.name}
        </p>
        <div className="flex items-center gap-1 mt-0.5">
          <Building2 className="w-3 h-3 text-gray-400" />
          <span className="text-xs text-gray-500 truncate">{product.bu}</span>
        </div>
      </div>

      {/* Description */}
      <p className="flex-1 text-sm text-gray-600 line-clamp-1 hidden sm:block">
        {product.brief_description}
      </p>

      {/* Horizons + Markets */}
      <div className="flex items-center gap-1.5 flex-shrink-0">
        {product.horizons.map((h) => (
          <HorizonBadge key={h} horizon={h} />
        ))}
        {product.markets.slice(0, 2).map((m) => (
          <span key={m} className="hidden md:inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-blue-50 text-blue-700 border border-blue-100">
            {m}
          </span>
        ))}
      </div>

      {/* Responsible */}
      <div className="hidden lg:flex items-center gap-1.5 flex-shrink-0 w-40">
        <div className="w-5 h-5 rounded-full bg-brand-100 flex items-center justify-center">
          <User className="w-3 h-3 text-brand-600" />
        </div>
        <span className="text-xs text-gray-600 truncate">{product.responsible}</span>
      </div>

      <ChevronRight className="w-4 h-4 text-gray-400 group-hover:text-brand-500 flex-shrink-0 transition-colors" />
    </div>
  )
}
