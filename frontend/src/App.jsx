
import { useState, useEffect, useRef } from "react";

import {
  BookOpen,
  Plus,
  ArrowUp,
  FileText,
  Library,
  MessageSquare,
  LoaderCircle,
  CircleAlert,
  PanelLeftClose,
  PanelLeftOpen
} from "lucide-react";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";

import "katex/dist/katex.min.css";

const API_URL =
  import.meta.env.VITE_API_URL || "http://localhost:8000";

function App() {

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [connected, setConnected] = useState(false);
  const [chunkCount, setChunkCount] = useState(0);
  const [sidebarOpen, setSidebarOpen] = useState(true);

  const bottomRef = useRef(null);

  // Check backend connection
  useEffect(() => {

    async function checkHealth() {
      try {
        const response = await fetch(`${API_URL}/health`);

        if (!response.ok) {
          throw new Error("Backend unavailable");
        }

        const data = await response.json();

        setConnected(true);
        setChunkCount(data.indexed_chunks);

      } catch {
        setConnected(false);
      }
    }

    checkHealth();

  }, []);

  // Automatically scroll to latest message
  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth"
    });
  }, [messages, loading]);


  async function sendQuestion(event) {

    event.preventDefault();

    const userQuestion = question.trim();

    if (!userQuestion || loading) return;

    setMessages(previous => [
      ...previous,
      {
        role: "user",
        content: userQuestion
      }
    ]);

    setQuestion("");
    setLoading(true);

    try {

      const response = await fetch(`${API_URL}/ask`, {
        method: "POST",

        headers: {
          "Content-Type": "application/json"
        },

        body: JSON.stringify({
          question: userQuestion
        })
      });

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();

      setConnected(true);

      setMessages(previous => [
        ...previous,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
          responseTime: data.response_time,
          status: data.status
        }
      ]);

    } catch {

      setMessages(previous => [
        ...previous,
        {
          role: "assistant",
          content:
            "Unable to retrieve an answer. Please check your backend connection and try again.",
          status: "error",
          sources: []
        }
      ]);

    } finally {

      setLoading(false);

    }
  }


  function newChat() {
    if (loading) return;

    setMessages([]);
    setQuestion("");
  }


  const suggestions = [
    "What is BFS?",
    "Explain alpha-beta pruning.",
    "What are intelligent agents?"
  ];


  return (

    <div className="flex h-dvh overflow-hidden bg-paper text-ink">

      {/* Sidebar */}

      {sidebarOpen && (

        <aside className="hidden md:flex w-72 shrink-0 flex-col bg-linen border-r border-edge p-5">

          <div className="flex items-center gap-3 mb-10">

            <BookOpen
              size={27}
              className="text-forest"
              strokeWidth={1.6}
            />

            <h1 className="font-serif text-xl font-semibold">
              ResearchMate.
            </h1>

          </div>


          <button
            onClick={newChat}
            disabled={loading}
            className="flex items-center justify-center gap-2 bg-forest text-paper py-3 rounded-lg hover:opacity-90 disabled:opacity-50"
          >

            <Plus size={18} />

            New research

          </button>


          <div className="mt-10">

            <div className="flex items-center gap-2 text-muted text-xs tracking-widest uppercase mb-4">

              <Library size={15} />

              Your library

            </div>


            <div className="flex items-start gap-3 border border-edge rounded-lg p-3">

              <FileText
                size={22}
                className="text-forest shrink-0"
              />

              <div>

                <p className="text-sm font-medium">
                  sample.pdf
                </p>

                <p className="text-xs text-muted mt-1">
                  Indexed research document
                </p>

              </div>

            </div>

          </div>


          <div className="mt-8">

            <p className="text-xs tracking-widest uppercase text-muted mb-4">
              Current conversation
            </p>

            {messages.filter(message =>
              message.role === "user"
            ).map((message, index) => (

              <div
                key={index}
                className="flex items-center gap-2 text-sm py-2 text-muted"
              >

                <MessageSquare
                  size={15}
                  className="shrink-0"
                />

                <span className="truncate">
                  {message.content}
                </span>

              </div>

            ))}

            {messages.length === 0 && (

              <p className="text-sm text-muted">
                No questions yet.
              </p>

            )}

          </div>


          <div className="mt-auto border-t border-edge pt-5">

            <div className="flex items-center gap-2 text-sm">

              <span
                className={`w-2 h-2 rounded-full ${
                  connected
                    ? "bg-green-700"
                    : "bg-red-500"
                }`}
              />

              {connected
                ? "Backend connected"
                : "Backend offline"}

            </div>

            <p className="text-xs text-muted mt-2">
              {chunkCount.toLocaleString()} indexed chunks
            </p>

          </div>

        </aside>

      )}


      {/* Main workspace */}

      <main className="flex-1 min-w-0 flex flex-col">

        <header className="flex items-center justify-between px-6 py-4 border-b border-edge">

          <div className="flex items-center gap-3">

            <button
              onClick={() => setSidebarOpen(!sidebarOpen)}
              aria-label="Toggle sidebar"
              className="hidden md:block text-muted hover:text-forest"
            >

              {sidebarOpen
                ? <PanelLeftClose size={20} />
                : <PanelLeftOpen size={20} />}

            </button>

            <span className="font-serif text-lg">
              Research workspace
            </span>

          </div>

          <button
            onClick={newChat}
            disabled={loading}
            className="text-muted hover:text-forest"
            aria-label="New research"
          >
            <Plus size={20} />
          </button>

        </header>


        {/* Messages */}

        <div className="flex-1 overflow-y-auto px-5 py-8">

          <div className="max-w-3xl mx-auto">

            {messages.length === 0 && (

              <div className="text-center py-16">

                <BookOpen
                  size={40}
                  strokeWidth={1.4}
                  className="mx-auto text-forest mb-6"
                />

                <p className="text-xs tracking-widest uppercase text-muted mb-4">
                  Your personal research space
                </p>

                <h2 className="font-serif text-5xl font-medium">
                  Stay curious.
                </h2>

                <p className="text-muted mt-5 leading-relaxed">
                  Good questions lead to better understanding.
                </p>


                <div className="mt-10 flex flex-wrap justify-center gap-3">

                  {suggestions.map(suggestion => (

                    <button
                      key={suggestion}
                      onClick={() => setQuestion(suggestion)}
                      className="border border-edge px-4 py-3 rounded-lg text-sm hover:bg-sage"
                    >

                      {suggestion}

                    </button>

                  ))}

                </div>

              </div>

            )}


            {messages.map((message, index) => (

              <div key={index} className="mb-8">

                {message.role === "user" ? (

                  <div className="flex justify-end">

                    <div className="bg-sage rounded-xl px-5 py-4 max-w-[85%]">

                      <p className="whitespace-pre-wrap">
                        {message.content}
                      </p>

                    </div>

                  </div>

                ) : (

                  <div>

                    <div className="flex items-center gap-2 mb-4 text-forest">

                      {message.status === "error"
                        ? <CircleAlert size={20} />
                        : <BookOpen size={20} />}

                      <span className="font-serif font-semibold">
                        ResearchMate
                      </span>

                    </div>


                    <div className="research-answer">

                      <ReactMarkdown
                        remarkPlugins={[
                          remarkGfm,
                          remarkMath
                        ]}
                        rehypePlugins={[
                          rehypeKatex
                        ]}
                      >

                        {message.content}

                      </ReactMarkdown>

                    </div>


                    {/* Retrieved sources */}

                    {message.sources?.length > 0 && (

                      <div className="mt-6">

                        <p className="text-xs tracking-widest uppercase text-muted mb-3">
                          Retrieved sources
                        </p>

                        <div className="grid sm:grid-cols-2 gap-3">

                          {message.sources.map(source => (

                            <div
                              key={source.source_id}
                              className="bg-sand border border-edge rounded-lg p-3"
                            >

                              <div className="flex items-center gap-2">

                                <FileText
                                  size={16}
                                  className="text-forest"
                                />

                                <span className="text-sm font-medium">
                                  Source {source.source_id}
                                </span>

                              </div>

                              <p className="text-sm mt-2 break-all">
                                {source.file}
                              </p>

                              <p className="text-xs text-muted mt-1">
                                Page {source.page}
                              </p>

                              <p className="text-xs text-muted mt-1">
                                Similarity: {source.similarity}
                              </p>

                            </div>

                          ))}

                        </div>

                      </div>

                    )}


                    {message.responseTime != null && (

                      <p className="text-xs text-muted mt-4">
                        Response generated in {message.responseTime}s
                      </p>

                    )}

                  </div>

                )}

              </div>

            ))}


            {loading && (

              <div className="flex items-center gap-3 text-muted py-4">

                <LoaderCircle
                  size={20}
                  className="animate-spin text-forest"
                />

                Searching your documents...

              </div>

            )}

            <div ref={bottomRef} />

          </div>

        </div>


        {/* Question input */}

        <footer className="px-5 pb-5 pt-3">

          <div className="max-w-3xl mx-auto">

            <form
              onSubmit={sendQuestion}
              className="flex items-center gap-3 bg-input border border-edge rounded-xl p-3 focus-within:border-forest"
            >

              <input
                value={question}
                onChange={event =>
                  setQuestion(event.target.value)
                }
                placeholder="What are you curious about?"
                className="flex-1 min-w-0 bg-transparent px-2 outline-none placeholder:text-muted"
                aria-label="Research question"
              />

              <button
                type="submit"
                disabled={loading || !question.trim()}
                aria-label="Send question"
                className="bg-forest text-paper p-3 rounded-lg disabled:opacity-40"
              >

                {loading
                  ? <LoaderCircle size={19} className="animate-spin" />
                  : <ArrowUp size={19} />}

              </button>

            </form>

            <p className="text-center text-xs text-muted mt-3">
              Grounded in your documents. Verify important information.
            </p>

          </div>

        </footer>

      </main>

    </div>

  );

}

export default App;
