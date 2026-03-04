import { useEffect } from 'react'
import { Product } from '../types/product'
import { HorizonBadge } from './HorizonBadge'
import {
  X, User, Building2, Target, AlertCircle, Lightbulb, Package, ExternalLink, Mail, MessageSquare
} from 'lucide-react'

interface Props {
  product: Product
  onClose: () => void
  onAskBruce: (product: Product) => void
}

export function ProductModal({ product, onClose, onAskBruce }: Props) {
  useEffect(() => {
    const handler = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose() }
    document.addEventListener('keydown', handler)
    document.body.style.overflow = 'hidden'
    return () => {
      document.removeEventListener('keydown', handler)
      document.body.style.overflow = ''
    }
  }, [onClose])

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-sm"
      onClick={(e) => { if (e.target === e.currentTarget) onClose() }}
    >
      <div className="bg-white rounded-2xl shadow-2xl w-full max-w-2xl max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="sticky top-0 bg-white z-10 border-b border-gray-100 px-6 py-4 flex items-start justify-between gap-4 rounded-t-2xl">
          <div className="flex-1 min-w-0">
            <h2 className="text-xl font-bold text-gray-900">{product.name}</h2>
            <div className="flex items-center gap-1.5 mt-1">
              <Building2 className="w-3.5 h-3.5 text-gray-400" />
              <span className="text-sm text-gray-500">{product.bu}</span>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-gray-400 hover:text-gray-600 hover:bg-gray-100 transition-colors flex-shrink-0"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="px-6 py-5 space-y-6">
          {/* Tags */}
          <div className="flex flex-wrap gap-2">
            {product.horizons.map((h) => <HorizonBadge key={h} horizon={h} />)}
            {product.markets.map((m) => (
              <span key={m} className="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-medium bg-blue-50 text-blue-700 border border-blue-100">
                {m}
              </span>
            ))}
          </div>

          {/* Description */}
          <p className="text-gray-600 text-sm leading-relaxed">{product.brief_description}</p>

          {/* Segments + Responsible */}
          <div className="flex flex-wrap gap-6 p-4 bg-gray-50 rounded-xl">
            <div className="flex items-start gap-2">
              <Target className="w-4 h-4 text-gray-400 mt-0.5 flex-shrink-0" />
              <div>
                <p className="text-xs text-gray-400 font-medium uppercase tracking-wide mb-1">Segmentos</p>
                <p className="text-sm text-gray-700">{product.market_segments.join(', ')}</p>
              </div>
            </div>
            <div className="flex items-start gap-2">
              <User className="w-4 h-4 text-gray-400 mt-0.5 flex-shrink-0" />
              <div>
                <p className="text-xs text-gray-400 font-medium uppercase tracking-wide mb-1">Responsável</p>
                <p className="text-sm text-gray-700">{product.responsible}</p>
                {product.responsible_email && (
                  <a href={`mailto:${product.responsible_email}`} className="flex items-center gap-1 text-xs text-brand-600 hover:text-brand-700 mt-0.5">
                    <Mail className="w-3 h-3" />
                    {product.responsible_email}
                  </a>
                )}
              </div>
            </div>
          </div>

          {/* Problem Solved */}
          {product.problem_solved && (
            <div>
              <div className="flex items-center gap-2 mb-3">
                <div className="p-1.5 bg-red-50 rounded-lg">
                  <AlertCircle className="w-4 h-4 text-red-500" />
                </div>
                <h3 className="font-semibold text-gray-900 text-sm">Problema que Resolve</h3>
              </div>
              <p className="text-sm text-gray-600 leading-relaxed pl-9">{product.problem_solved}</p>
            </div>
          )}

          {/* Use Cases */}
          {product.use_cases.length > 0 && (
            <div>
              <div className="flex items-center gap-2 mb-3">
                <div className="p-1.5 bg-blue-50 rounded-lg">
                  <Lightbulb className="w-4 h-4 text-blue-500" />
                </div>
                <h3 className="font-semibold text-gray-900 text-sm">Casos de Uso</h3>
              </div>
              <ul className="space-y-2 pl-9">
                {product.use_cases.map((uc, i) => (
                  <li key={i} className="flex items-start gap-2">
                    <span className="w-5 h-5 rounded-full bg-blue-100 text-blue-700 text-xs font-semibold flex items-center justify-center flex-shrink-0 mt-0.5">
                      {i + 1}
                    </span>
                    <span className="text-sm text-gray-600">{uc}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Solutions */}
          {product.solutions.length > 0 && (
            <div>
              <div className="flex items-center gap-2 mb-3">
                <div className="p-1.5 bg-green-50 rounded-lg">
                  <Package className="w-4 h-4 text-green-500" />
                </div>
                <h3 className="font-semibold text-gray-900 text-sm">Soluções / Ofertas</h3>
              </div>
              <div className="space-y-3 pl-9">
                {product.solutions.map((sol, i) => (
                  <div key={i} className="p-3 bg-gray-50 rounded-lg border border-gray-100">
                    <p className="text-sm font-semibold text-gray-800 mb-1">{sol.name}</p>
                    <p className="text-xs text-gray-600 leading-relaxed">{sol.summary}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Doc Links */}
          {product.doc_links.length > 0 && (
            <div>
              <h3 className="font-semibold text-gray-900 text-sm mb-3">Documentações e Recursos</h3>
              <div className="flex flex-wrap gap-2">
                {product.doc_links.map((link, i) => (
                  <a
                    key={i}
                    href={link.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-gray-200 text-xs text-gray-700 hover:border-brand-400 hover:text-brand-600 hover:bg-brand-50 transition-all"
                  >
                    <ExternalLink className="w-3.5 h-3.5" />
                    {link.label}
                  </a>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* Footer CTA */}
        <div className="sticky bottom-0 bg-white border-t border-gray-100 px-6 py-4 flex items-center justify-end gap-3 rounded-b-2xl">
          <button
            onClick={onClose}
            className="px-4 py-2 text-sm text-gray-600 hover:text-gray-800 hover:bg-gray-100 rounded-lg transition-colors"
          >
            Fechar
          </button>
          <button
            onClick={() => { onClose(); onAskBruce(product) }}
            className="inline-flex items-center gap-2 px-4 py-2 bg-brand-600 text-white text-sm font-medium rounded-lg hover:bg-brand-700 transition-colors"
          >
            <MessageSquare className="w-4 h-4" />
            Perguntar ao Bruce
          </button>
        </div>
      </div>
    </div>
  )
}
