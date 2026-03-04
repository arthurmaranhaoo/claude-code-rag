import { useState, useRef, useEffect } from 'react'
import { ChatMessage, Product } from '../types/product'
import { sendChat } from '../api/client'
import { Send, X, Minimize2, Bot, User, Loader2, MessageSquare } from 'lucide-react'
import ReactMarkdown from 'react-markdown'

interface Props {
  initialProduct?: Product | null
  onClose: () => void
}

export function BruceChat({ initialProduct, onClose }: Props) {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: 'assistant',
      content: `Olá! Sou o **Bruce Assistente** 👋\n\nEstou aqui para ajudar você com informações sobre o portfólio da Trillia. ${initialProduct ? `Vi que você está interessado no **${initialProduct.name}** — ótima escolha!` : 'Pode me perguntar sobre qualquer produto, dores de clientes, objeções ou estratégias de venda.'}\n\nComo posso ajudar?\n\n---\nGostaria de aprofundar em algum tema? Escolha um tópico abaixo ou digite sua dúvida:\n- **Dores e Necessidades:** Problemas que o cliente enfrenta e como abordá-los.\n- **Solução e Funcionalidades:** Detalhes técnicos e ofertas específicas.\n- **Cases e Exemplos:** Provas sociais e ROI (apenas se disponível no material).\n- **Precificação e Comercial:** Tiers, tabelas de preço e decks de apresentação.\n- **Objeções:** Como contornar as principais barreiras de compra.`,
    },
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [minimized, setMinimized] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const inputRef = useRef<HTMLTextAreaElement>(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  useEffect(() => {
    if (!minimized && inputRef.current) {
      inputRef.current.focus()
    }
  }, [minimized])

  const handleSend = async () => {
    const text = input.trim()
    if (!text || loading) return

    const userMsg: ChatMessage = { role: 'user', content: text }
    setMessages((prev) => [...prev, userMsg])
    setInput('')
    setLoading(true)

    try {
      const history = messages.filter((m) => m.role !== 'assistant' || messages.indexOf(m) > 0)
      const res = await sendChat(text, history, initialProduct?.id)
      setMessages((prev) => [...prev, { role: 'assistant', content: res.response }])
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: 'Ops, tive um problema ao processar sua mensagem. Tente novamente em instantes.' },
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  if (minimized) {
    return (
      <button
        onClick={() => setMinimized(false)}
        className="fixed bottom-6 right-6 z-50 flex items-center gap-2 px-4 py-3 bg-brand-600 text-white rounded-2xl shadow-xl hover:bg-brand-700 transition-all"
      >
        <MessageSquare className="w-5 h-5" />
        <span className="font-semibold text-sm">Bruce Assistente</span>
        {messages.length > 1 && (
          <span className="ml-1 px-1.5 py-0.5 bg-white text-brand-600 text-xs font-bold rounded-full">
            {messages.filter((m) => m.role === 'assistant').length}
          </span>
        )}
      </button>
    )
  }

  return (
    <div className="fixed bottom-6 right-6 z-50 w-[400px] max-w-[calc(100vw-2rem)] bg-white rounded-2xl shadow-2xl border border-gray-200 flex flex-col overflow-hidden" style={{ height: '560px' }}>
      {/* Header */}
      <div className="flex items-center gap-3 px-4 py-3 bg-brand-600 text-white flex-shrink-0">
        <div className="w-8 h-8 rounded-full bg-white/20 flex items-center justify-center">
          <Bot className="w-4 h-4" />
        </div>
        <div className="flex-1 min-w-0">
          <p className="font-semibold text-sm">Bruce Assistente</p>
          {initialProduct && (
            <p className="text-xs text-white/70 truncate">Contexto: {initialProduct.name}</p>
          )}
        </div>
        <button
          onClick={() => setMinimized(true)}
          className="p-1.5 rounded-lg hover:bg-white/10 transition-colors"
          title="Minimizar"
        >
          <Minimize2 className="w-4 h-4" />
        </button>
        <button
          onClick={onClose}
          className="p-1.5 rounded-lg hover:bg-white/10 transition-colors"
          title="Fechar"
        >
          <X className="w-4 h-4" />
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4 bg-gray-50">
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-2 ${msg.role === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
            <div className={`w-7 h-7 rounded-full flex-shrink-0 flex items-center justify-center ${
              msg.role === 'assistant' ? 'bg-brand-600' : 'bg-gray-200'
            }`}>
              {msg.role === 'assistant'
                ? <Bot className="w-3.5 h-3.5 text-white" />
                : <User className="w-3.5 h-3.5 text-gray-600" />
              }
            </div>
            <div className={`max-w-[80%] rounded-2xl px-3.5 py-2.5 text-sm ${
              msg.role === 'user'
                ? 'bg-brand-600 text-white rounded-tr-sm'
                : 'bg-white border border-gray-200 text-gray-800 rounded-tl-sm shadow-sm'
            }`}>
              {msg.role === 'assistant' ? (
                <div className="prose prose-sm max-w-none prose-p:my-1 prose-ul:my-1 prose-li:my-0 prose-headings:font-semibold prose-strong:font-semibold">
                  <ReactMarkdown>{msg.content}</ReactMarkdown>
                </div>
              ) : (
                <p className="whitespace-pre-wrap">{msg.content}</p>
              )}
            </div>
          </div>
        ))}

        {loading && (
          <div className="flex gap-2">
            <div className="w-7 h-7 rounded-full bg-brand-600 flex-shrink-0 flex items-center justify-center">
              <Bot className="w-3.5 h-3.5 text-white" />
            </div>
            <div className="bg-white border border-gray-200 rounded-2xl rounded-tl-sm px-4 py-3 shadow-sm">
              <Loader2 className="w-4 h-4 text-brand-500 animate-spin" />
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="flex-shrink-0 border-t border-gray-100 px-3 py-3 bg-white">
        <div className="flex items-end gap-2">
          <textarea
            ref={inputRef}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Digite sua pergunta..."
            rows={1}
            className="flex-1 resize-none text-sm border border-gray-200 rounded-xl px-3 py-2 focus:outline-none focus:ring-2 focus:ring-brand-400 focus:border-transparent placeholder:text-gray-400 max-h-32 overflow-y-auto"
            style={{ minHeight: '40px' }}
          />
          <button
            onClick={handleSend}
            disabled={!input.trim() || loading}
            className="w-10 h-10 rounded-xl bg-brand-600 flex items-center justify-center text-white hover:bg-brand-700 transition-colors disabled:opacity-40 disabled:cursor-not-allowed flex-shrink-0"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
        <p className="text-xs text-gray-400 mt-1.5 pl-1">Enter para enviar · Shift+Enter para nova linha</p>
      </div>
    </div>
  )
}
