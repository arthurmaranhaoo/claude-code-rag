export interface DocLink {
  label: string
  url: string
}

export interface Solution {
  name: string
  summary: string
}

export interface Product {
  id: number
  name: string
  bu: string
  markets: string[]
  horizons: string[]
  brief_description: string
  market_segments: string[]
  responsible: string
  responsible_email?: string
  problem_solved?: string
  use_cases: string[]
  solutions: Solution[]
  doc_links: DocLink[]
  tags: string[]
  created_at?: string
  updated_at?: string
}

export interface Filters {
  bus: string[]
  markets: string[]
  horizons: string[]
}

export interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
}
