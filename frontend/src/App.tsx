import { useState, useEffect, useCallback } from 'react'
import { Product, Filters } from './types/product'
import { fetchProducts, fetchFilters } from './api/client'
import { ProductCard } from './components/ProductCard'
import { ProductListItem } from './components/ProductListItem'
import { ProductModal } from './components/ProductModal'
import { FilterBar } from './components/FilterBar'
import { BruceChat } from './components/BruceChat'
import { LayoutGrid, List, MessageSquare, RefreshCw, AlertCircle, Package } from 'lucide-react'

type ViewMode = 'grid' | 'list'

interface ActiveFilters {
  search: string
  bu: string
  market: string
  horizon: string
}

const EMPTY_FILTERS: ActiveFilters = { search: '', bu: '', market: '', horizon: '' }

function App() {
  const [products, setProducts] = useState<Product[]>([])
  const [filters, setFilters] = useState<Filters>({ bus: [], markets: [], horizons: [] })
  const [active, setActive] = useState<ActiveFilters>(EMPTY_FILTERS)
  const [view, setView] = useState<ViewMode>('grid')
  const [selectedProduct, setSelectedProduct] = useState<Product | null>(null)
  const [bruceOpen, setBruceOpen] = useState(false)
  const [bruceProduct, setBruceProduct] = useState<Product | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const loadData = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [prods, fils] = await Promise.all([
        fetchProducts({
          bu: active.bu || undefined,
          market: active.market || undefined,
          horizon: active.horizon || undefined,
          search: active.search || undefined,
        }),
        fetchFilters(),
      ])
      setProducts(prods)
      setFilters(fils)
    } catch {
      setError('Não foi possível carregar os produtos. Verifique se o servidor está rodando.')
    } finally {
      setLoading(false)
    }
  }, [active])

  useEffect(() => {
    loadData()
  }, [loadData])

  const handleFilterChange = (key: keyof ActiveFilters, value: string) => {
    setActive((prev) => ({ ...prev, [key]: value }))
  }

  const handleClearFilters = () => setActive(EMPTY_FILTERS)

  const handleAskBruce = (product: Product) => {
    setBruceProduct(product)
    setBruceOpen(true)
  }

  const handleOpenBruce = () => {
    setBruceProduct(null)
    setBruceOpen(true)
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navbar */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-30">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-lg bg-brand-600 flex items-center justify-center">
                <Package className="w-4 h-4 text-white" />
              </div>
              <div>
                <h1 className="font-bold text-gray-900 text-lg leading-tight">Bruce Assistente</h1>
                <p className="text-xs text-gray-500 leading-tight">Portfólio de Produtos · Trillia</p>
              </div>
            </div>

            <button
              onClick={handleOpenBruce}
              className="inline-flex items-center gap-2 px-4 py-2 bg-brand-600 text-white text-sm font-medium rounded-xl hover:bg-brand-700 transition-colors shadow-sm"
            >
              <MessageSquare className="w-4 h-4" />
              <span className="hidden sm:inline">Falar com Bruce</span>
            </button>
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
        {/* Filters */}
        <div className="bg-white border border-gray-200 rounded-xl p-4 mb-6">
          <FilterBar
            filters={filters}
            active={active}
            onChange={handleFilterChange}
            onClear={handleClearFilters}
          />
        </div>

        {/* Toolbar */}
        <div className="flex items-center justify-between mb-4">
          <p className="text-sm text-gray-500">
            {loading ? 'Carregando...' : `${products.length} produto${products.length !== 1 ? 's' : ''} encontrado${products.length !== 1 ? 's' : ''}`}
          </p>
          <div className="flex items-center gap-2">
            <button
              onClick={() => loadData()}
              className="p-2 rounded-lg text-gray-400 hover:text-gray-600 hover:bg-gray-100 transition-colors"
              title="Recarregar"
            >
              <RefreshCw className="w-4 h-4" />
            </button>
            <div className="flex items-center bg-gray-100 rounded-lg p-1">
              <button
                onClick={() => setView('grid')}
                className={`p-1.5 rounded-md transition-colors ${view === 'grid' ? 'bg-white shadow-sm text-brand-600' : 'text-gray-400 hover:text-gray-600'}`}
                title="Grade"
              >
                <LayoutGrid className="w-4 h-4" />
              </button>
              <button
                onClick={() => setView('list')}
                className={`p-1.5 rounded-md transition-colors ${view === 'list' ? 'bg-white shadow-sm text-brand-600' : 'text-gray-400 hover:text-gray-600'}`}
                title="Lista"
              >
                <List className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>

        {/* Error */}
        {error && (
          <div className="flex items-center gap-3 p-4 bg-red-50 border border-red-200 rounded-xl text-red-700 mb-6">
            <AlertCircle className="w-5 h-5 flex-shrink-0" />
            <p className="text-sm">{error}</p>
          </div>
        )}

        {/* Products */}
        {loading ? (
          <div className={view === 'grid' ? 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4' : 'space-y-3'}>
            {Array.from({ length: 6 }).map((_, i) => (
              <div key={i} className="bg-white rounded-xl border border-gray-200 p-5 animate-pulse">
                <div className="h-4 bg-gray-200 rounded w-3/4 mb-3" />
                <div className="h-3 bg-gray-200 rounded w-1/2 mb-4" />
                <div className="h-3 bg-gray-200 rounded w-full mb-2" />
                <div className="h-3 bg-gray-200 rounded w-4/5" />
              </div>
            ))}
          </div>
        ) : products.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20 text-gray-400">
            <Package className="w-12 h-12 mb-4 opacity-40" />
            <p className="text-lg font-medium">Nenhum produto encontrado</p>
            <p className="text-sm mt-1">Tente ajustar os filtros ou limpar a busca</p>
          </div>
        ) : view === 'grid' ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {products.map((product) => (
              <ProductCard
                key={product.id}
                product={product}
                onClick={() => setSelectedProduct(product)}
              />
            ))}
          </div>
        ) : (
          <div className="space-y-3">
            {products.map((product) => (
              <ProductListItem
                key={product.id}
                product={product}
                onClick={() => setSelectedProduct(product)}
              />
            ))}
          </div>
        )}
      </main>

      {/* Product Modal */}
      {selectedProduct && (
        <ProductModal
          product={selectedProduct}
          onClose={() => setSelectedProduct(null)}
          onAskBruce={(p) => handleAskBruce(p)}
        />
      )}

      {/* Bruce Chat */}
      {bruceOpen && (
        <BruceChat
          initialProduct={bruceProduct}
          onClose={() => { setBruceOpen(false); setBruceProduct(null) }}
        />
      )}

      {/* Floating Bruce button (when chat is closed) */}
      {!bruceOpen && (
        <button
          onClick={handleOpenBruce}
          className="fixed bottom-6 right-6 z-40 flex items-center gap-2 px-4 py-3 bg-brand-600 text-white rounded-2xl shadow-xl hover:bg-brand-700 transition-all sm:hidden"
        >
          <MessageSquare className="w-5 h-5" />
        </button>
      )}
    </div>
  )
}

export default App
