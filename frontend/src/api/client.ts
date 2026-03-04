import { Product, Filters, ChatMessage } from '../types/product'

const BASE = '/api'

export async function fetchProducts(params?: {
  bu?: string
  market?: string
  horizon?: string
  search?: string
}): Promise<Product[]> {
  const url = new URL(`${BASE}/products`, window.location.origin)
  if (params?.bu) url.searchParams.set('bu', params.bu)
  if (params?.market) url.searchParams.set('market', params.market)
  if (params?.horizon) url.searchParams.set('horizon', params.horizon)
  if (params?.search) url.searchParams.set('search', params.search)
  const res = await fetch(url.toString())
  if (!res.ok) throw new Error('Failed to fetch products')
  return res.json()
}

export async function fetchProduct(id: number): Promise<Product> {
  const res = await fetch(`${BASE}/products/${id}`)
  if (!res.ok) throw new Error('Failed to fetch product')
  return res.json()
}

export async function fetchFilters(): Promise<Filters> {
  const res = await fetch(`${BASE}/filters`)
  if (!res.ok) throw new Error('Failed to fetch filters')
  return res.json()
}

export async function sendChat(
  message: string,
  history: ChatMessage[],
  productId?: number
): Promise<{ response: string; sources: string[] }> {
  const res = await fetch(`${BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, history, product_id: productId }),
  })
  if (!res.ok) throw new Error('Failed to send message')
  return res.json()
}

export async function uploadDocument(file: File): Promise<void> {
  const form = new FormData()
  form.append('file', file)
  const res = await fetch(`${BASE}/documents/upload`, { method: 'POST', body: form })
  if (!res.ok) throw new Error('Failed to upload document')
}

export async function fetchDocuments(): Promise<string[]> {
  const res = await fetch(`${BASE}/documents`)
  if (!res.ok) throw new Error('Failed to fetch documents')
  const data = await res.json()
  return data.documents
}
