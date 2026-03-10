import { useState } from 'react'
import { predictChurn } from './predictChurn'

// ---------------------------------------------------------------------------
// Quick-fill example scenarios — verified against the original Python model.
// ---------------------------------------------------------------------------
const EXAMPLES = [
  {
    label: 'Very High Day Charge',
    description: 'Day charge > $54 triggers churn immediately',
    expected: 'True',
    values: { international_plan: 'No', total_day_minutes: '230', total_day_charge: '55.00', total_eve_minutes: '200', customer_service_calls: '1' },
  },
  {
    label: 'Intl Plan + High Evening',
    description: 'International plan with heavy evening usage',
    expected: 'True',
    values: { international_plan: 'Yes', total_day_minutes: '200', total_day_charge: '38.50', total_eve_minutes: '225', customer_service_calls: '1' },
  },
  {
    label: 'Many Service Calls',
    description: '4+ calls to support signal customer frustration',
    expected: 'True',
    values: { international_plan: 'No', total_day_minutes: '100', total_day_charge: '27.00', total_eve_minutes: '160', customer_service_calls: '4' },
  },
  {
    label: 'Intl Plan + Multiple Issues',
    description: 'International plan combined with elevated charges',
    expected: 'True',
    values: { international_plan: 'Yes', total_day_minutes: '150', total_day_charge: '27.00', total_eve_minutes: '180', customer_service_calls: '2' },
  },
  {
    label: 'Typical Customer',
    description: 'Average usage, no risk factors',
    expected: 'False',
    values: { international_plan: 'No', total_day_minutes: '150', total_day_charge: '25.00', total_eve_minutes: '180', customer_service_calls: '1' },
  },
  {
    label: 'Low Usage Customer',
    description: 'Light usage, no support calls',
    expected: 'False',
    values: { international_plan: 'No', total_day_minutes: '80', total_day_charge: '12.00', total_eve_minutes: '100', customer_service_calls: '0' },
  },
]

const FIELDS = [
  { key: 'total_day_minutes',       label: 'Total Day Minutes',        placeholder: 'e.g. 150.0', step: 'any',  hint: 'Total minutes of daytime calls' },
  { key: 'total_day_charge',        label: 'Total Day Charge ($)',      placeholder: 'e.g. 25.50', step: 'any',  hint: 'Most important feature — high values strongly predict churn' },
  { key: 'total_eve_minutes',       label: 'Total Evening Minutes',     placeholder: 'e.g. 200.0', step: 'any',  hint: 'Total minutes of evening calls' },
  { key: 'customer_service_calls',  label: 'Customer Service Calls',    placeholder: 'e.g. 2',     step: '1', min: '0', hint: 'More than 3 calls is a strong churn signal' },
]

// ---------------------------------------------------------------------------
// Modal content
// ---------------------------------------------------------------------------
const MODALS = {
  howItWorks: {
    title: 'How the Model Works',
    content: (
      <div className="space-y-3 text-sm text-slate-600 leading-relaxed">
        <p>
          The predictor uses a <strong>Decision Tree</strong> model trained on historical
          telecom subscriber data. Each node in the tree splits on a feature threshold;
          each leaf returns <em>True</em> (will churn) or <em>False</em> (will stay).
        </p>
        <div>
          <p className="font-semibold text-slate-700 mb-1">Primary tree splits:</p>
          <ul className="list-disc list-inside space-y-1">
            <li><code className="bg-slate-100 px-1 rounded">total_day_charge &gt; $43.43</code> → high-risk branch</li>
            <li><code className="bg-slate-100 px-1 rounded">total_day_charge &gt; $54.14</code> → churn immediately</li>
            <li><code className="bg-slate-100 px-1 rounded">customer_service_calls &gt; 3</code> → frustration signal</li>
            <li>International Plan = <strong>Yes</strong> + elevated charges or evening minutes</li>
          </ul>
        </div>
        <div>
          <p className="font-semibold text-slate-700 mb-1">Why most results are "False":</p>
          <p>
            Churn is a rare event — only ~14–15% of customers churn in the training data.
            The model learned that "False" is the safe default. To trigger "True" you need
            extreme billing values or a combination of risk factors.
          </p>
        </div>
        <div>
          <p className="font-semibold text-slate-700 mb-1">Feature importance ranking:</p>
          <ol className="list-decimal list-inside space-y-0.5">
            <li>Total Day Charge</li>
            <li>Total Evening Minutes</li>
            <li>Customer Service Calls</li>
            <li>International Plan</li>
            <li>Total Day Minutes</li>
          </ol>
        </div>
      </div>
    ),
  },
  modelInfo: {
    title: 'Model Info',
    content: (
      <div className="space-y-2 text-sm text-slate-600">
        <div className="grid grid-cols-2 gap-x-4 gap-y-3">
          {[
            ['Model type',      'Decision Tree'],
            ['Training platform', 'BigML'],
            ['Dataset',         'Churn in the Telecom Industry'],
            ['Original features', '20 attributes'],
            ['Selected features', '5 (top by importance)'],
            ['Base churn rate',  '~14–15%'],
            ['Model export',    'BigML Actionable Model Download (Python)'],
            ['Ported to',       'JavaScript (runs client-side)'],
          ].map(([k, v]) => (
            <div key={k}>
              <p className="text-xs font-semibold text-slate-400 uppercase tracking-wide">{k}</p>
              <p className="font-medium text-slate-700">{v}</p>
            </div>
          ))}
        </div>
        <p className="text-xs text-slate-400 pt-2 border-t border-slate-100 mt-3">
          Data was analyzed in BigML. The 5 most important features were selected
          via feature importance ranking. The decision tree logic was exported as
          Python code and ported to JavaScript for this web app.
        </p>
      </div>
    ),
  },
  techStack: {
    title: 'Implementation',
    content: (
      <div className="space-y-4 text-sm text-slate-600">
        <div>
          <p className="font-semibold text-slate-700 mb-2">Tech Stack</p>
          <div className="space-y-2">
            {[
              ['⚛️  React 18',       'UI framework — component-based architecture'],
              ['⚡  Vite',           'Build tool — instant HMR, fast production builds'],
              ['🎨  Tailwind CSS v3', 'Utility-first styling — no custom CSS needed'],
              ['🔢  Vanilla JS',     'No ML library — model logic runs entirely in the browser'],
            ].map(([tech, desc]) => (
              <div key={tech} className="flex gap-3 items-start">
                <span className="font-mono text-xs bg-slate-100 px-2 py-1 rounded whitespace-nowrap">{tech}</span>
                <span className="text-slate-500 text-xs leading-relaxed pt-0.5">{desc}</span>
              </div>
            ))}
          </div>
        </div>
        <div>
          <p className="font-semibold text-slate-700 mb-2">ML Pipeline</p>
          <ol className="list-decimal list-inside space-y-1 text-slate-500">
            <li>Dataset analyzed in <strong className="text-slate-700">BigML</strong></li>
            <li>Decision tree trained with default settings</li>
            <li>Top 5 features selected by importance score</li>
            <li>New tree trained on 5 features only</li>
            <li>Model exported via <em>Actionable Model Download</em> (Python)</li>
            <li>Python if-else logic ported 1:1 to JavaScript</li>
          </ol>
        </div>
        <div className="bg-slate-50 rounded-lg p-3 text-xs text-slate-500">
          <strong>No backend required.</strong> The model runs entirely client-side — prediction
          is instant and works offline after the page loads.
        </div>
        <div className="pt-1">
          <a
            href="https://github.com/DenysBabin/predictive-analytics-dashboard#"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-2 text-xs text-slate-600 hover:text-slate-900 font-medium transition-colors"
          >
            <svg className="w-4 h-4" viewBox="0 0 24 24" fill="currentColor">
              <path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0 0 24 12c0-6.63-5.37-12-12-12z"/>
            </svg>
            View source on GitHub
          </a>
        </div>
      </div>
    ),
  },
}

// ---------------------------------------------------------------------------
// Modal component
// ---------------------------------------------------------------------------
function Modal({ id, onClose }) {
  if (!id) return null
  const { title, content } = MODALS[id]
  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-sm"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-2xl shadow-2xl w-full max-w-md max-h-[90vh] overflow-y-auto"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between p-5 border-b border-slate-100">
          <h2 className="font-bold text-slate-800 text-base">{title}</h2>
          <button
            onClick={onClose}
            className="w-8 h-8 rounded-full flex items-center justify-center text-slate-400 hover:text-slate-600 hover:bg-slate-100 transition"
          >
            ✕
          </button>
        </div>
        <div className="p-5">{content}</div>
      </div>
    </div>
  )
}

// ---------------------------------------------------------------------------
// Main App
// ---------------------------------------------------------------------------
const INITIAL = {
  international_plan: 'No',
  total_day_minutes: '',
  total_day_charge: '',
  total_eve_minutes: '',
  customer_service_calls: '',
}

export default function App() {
  const [form, setForm] = useState(INITIAL)
  const [result, setResult] = useState(null)
  const [errors, setErrors] = useState({})
  const [activeExample, setActiveExample] = useState(null)
  const [modal, setModal] = useState(null)

  function validate() {
    const e = {}
    FIELDS.forEach(({ key, step }) => {
      const val = form[key]
      if (val === '' || isNaN(Number(val))) {
        e[key] = 'Please enter a valid number'
      } else if (step === '1' && !Number.isInteger(Number(val))) {
        e[key] = 'Please enter a whole number'
      }
    })
    return e
  }

  function handleChange(e) {
    setForm((prev) => ({ ...prev, [e.target.name]: e.target.value }))
    setErrors((prev) => ({ ...prev, [e.target.name]: undefined }))
    setResult(null)
    setActiveExample(null)
  }

  function handleSubmit(e) {
    e.preventDefault()
    const errs = validate()
    if (Object.keys(errs).length > 0) { setErrors(errs); return }
    const prediction = predictChurn({
      international_plan: form.international_plan,
      total_day_minutes: Number(form.total_day_minutes),
      total_day_charge: Number(form.total_day_charge),
      total_eve_minutes: Number(form.total_eve_minutes),
      customer_service_calls: Number(form.customer_service_calls),
    })
    setResult(prediction)
  }

  function applyExample(idx) {
    setForm(EXAMPLES[idx].values)
    setErrors({})
    setResult(null)
    setActiveExample(idx)
  }

  const churn = result === 'True'

  return (
    <>
      <Modal id={modal} onClose={() => setModal(null)} />

      <div className="min-h-screen bg-gradient-to-br from-slate-100 to-blue-50 p-4 lg:p-8">
        <div className="max-w-5xl mx-auto">

          {/* Page header */}
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-14 h-14 bg-blue-600 rounded-2xl mb-3 shadow-lg">
              <svg className="w-7 h-7 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2}
                  d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
              </svg>
            </div>
            <h1 className="text-3xl font-bold text-slate-800">Telecom Churn Predictor</h1>
            <p className="text-slate-500 mt-1 text-sm">
              Decision Tree model · 5 key features · BigML
            </p>
          </div>

          {/* Two-column layout */}
          <div className="flex flex-col lg:flex-row gap-6 items-start">

            {/* ── LEFT: form — sticky so it stays visible while scrolling examples ── */}
            <div className="flex-1 bg-white rounded-2xl shadow-xl p-7 lg:sticky lg:top-8 lg:self-start">
              <form onSubmit={handleSubmit} noValidate>
                <div className="space-y-4">

                  {/* International Plan */}
                  <div>
                    <label className="block text-sm font-semibold text-slate-700 mb-1">
                      International Plan
                    </label>
                    <select
                      name="international_plan"
                      value={form.international_plan}
                      onChange={handleChange}
                      className="w-full border border-slate-300 rounded-lg px-4 py-2.5 text-slate-800 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition"
                    >
                      <option value="No">No</option>
                      <option value="Yes">Yes</option>
                    </select>
                    <p className="text-xs text-slate-400 mt-1">Having an international plan is a secondary risk factor</p>
                  </div>

                  {/* Numeric fields */}
                  {FIELDS.map(({ key, label, placeholder, step, min, hint }) => (
                    <div key={key}>
                      <label className="block text-sm font-semibold text-slate-700 mb-1">{label}</label>
                      <input
                        type="number"
                        name={key}
                        value={form[key]}
                        onChange={handleChange}
                        placeholder={placeholder}
                        step={step}
                        min={min}
                        className={`w-full border rounded-lg px-4 py-2.5 text-slate-800 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition ${
                          errors[key] ? 'border-red-400 bg-red-50' : 'border-slate-300'
                        }`}
                      />
                      {errors[key]
                        ? <p className="text-red-500 text-xs mt-1">{errors[key]}</p>
                        : <p className="text-xs text-slate-400 mt-1">{hint}</p>
                      }
                    </div>
                  ))}
                </div>

                <button
                  type="submit"
                  className="mt-6 w-full bg-blue-600 hover:bg-blue-700 active:bg-blue-800 text-white font-semibold py-3 px-6 rounded-xl transition shadow-md hover:shadow-lg text-base"
                >
                  Predict Churn
                </button>
              </form>

              {/* Result */}
              {result !== null && (
                <div className={`mt-5 rounded-xl p-5 border-2 flex items-center gap-4 ${churn ? 'bg-red-50 border-red-300' : 'bg-green-50 border-green-300'}`}>
                  <div className={`flex-shrink-0 w-12 h-12 rounded-full flex items-center justify-center text-2xl ${churn ? 'bg-red-100' : 'bg-green-100'}`}>
                    {churn ? '⚠️' : '✅'}
                  </div>
                  <div>
                    <p className={`text-xl font-bold ${churn ? 'text-red-700' : 'text-green-700'}`}>
                      {churn ? 'Customer will likely churn' : 'Customer will stay'}
                    </p>
                    <p className={`text-sm mt-0.5 ${churn ? 'text-red-500' : 'text-green-600'}`}>
                      Churn = <span className="font-semibold">{result}</span>
                    </p>
                  </div>
                </div>
              )}
            </div>

            {/* ── RIGHT: info + examples ── */}
            <div className="w-full lg:w-72 xl:w-80 flex-shrink-0 space-y-4">

              {/* Info buttons */}
              <div className="bg-white rounded-2xl shadow-xl p-5">
                <p className="text-xs font-semibold text-slate-400 uppercase tracking-wide mb-3">
                  About this project
                </p>
                <div className="flex flex-col gap-2">
                  {[
                    { id: 'howItWorks', icon: '🌳', label: 'How the Model Works', color: 'blue' },
                    { id: 'modelInfo',  icon: '📊', label: 'Model Info',           color: 'violet' },
                    { id: 'techStack',  icon: '⚙️',  label: 'Implementation',      color: 'slate' },
                  ].map(({ id, icon, label, color }) => {
                    const colors = {
                      blue:   'border-blue-200   hover:border-blue-400   hover:bg-blue-50   text-blue-700',
                      violet: 'border-violet-200 hover:border-violet-400 hover:bg-violet-50 text-violet-700',
                      slate:  'border-slate-200  hover:border-slate-400  hover:bg-slate-50  text-slate-700',
                    }
                    return (
                      <button
                        key={id}
                        onClick={() => setModal(id)}
                        className={`flex items-center gap-3 w-full text-left border rounded-xl px-4 py-3 transition ${colors[color]}`}
                      >
                        <span className="text-lg">{icon}</span>
                        <span className="text-sm font-semibold">{label}</span>
                        <span className="ml-auto text-xs opacity-50">→</span>
                      </button>
                    )
                  })}
                </div>
              </div>

              {/* Examples panel */}
              <div className="bg-white rounded-2xl shadow-xl p-6">
                <h2 className="text-base font-bold text-slate-700 mb-1">Quick Examples</h2>
                <p className="text-xs text-slate-400 mb-4 leading-snug">
                  Click any scenario to auto-fill the form. Covers all major decision tree branches.
                </p>

                <p className="text-xs font-semibold text-red-500 uppercase tracking-wide mb-2">Will Churn</p>
                <div className="space-y-2 mb-5">
                  {EXAMPLES.filter((e) => e.expected === 'True').map((ex) => {
                    const idx = EXAMPLES.indexOf(ex)
                    return (
                      <button
                        key={idx}
                        onClick={() => applyExample(idx)}
                        className={`w-full text-left rounded-xl border px-4 py-3 transition ${
                          activeExample === idx ? 'border-red-400 bg-red-50' : 'border-slate-200 hover:border-red-300 hover:bg-red-50'
                        }`}
                      >
                        <div className="flex items-center justify-between">
                          <span className="text-sm font-semibold text-slate-700">{ex.label}</span>
                          <span className="text-xs font-bold text-red-500 bg-red-100 px-2 py-0.5 rounded-full">Churn</span>
                        </div>
                        <p className="text-xs text-slate-400 mt-0.5">{ex.description}</p>
                        <div className="mt-2 text-xs text-slate-500 space-y-0.5">
                          <div>Intl Plan: <span className="font-medium">{ex.values.international_plan}</span></div>
                          <div>Day Charge: <span className="font-medium">${ex.values.total_day_charge}</span></div>
                          <div>Eve Min: <span className="font-medium">{ex.values.total_eve_minutes}</span></div>
                          <div>Service Calls: <span className="font-medium">{ex.values.customer_service_calls}</span></div>
                        </div>
                      </button>
                    )
                  })}
                </div>

                <p className="text-xs font-semibold text-green-600 uppercase tracking-wide mb-2">Will Stay</p>
                <div className="space-y-2">
                  {EXAMPLES.filter((e) => e.expected === 'False').map((ex) => {
                    const idx = EXAMPLES.indexOf(ex)
                    return (
                      <button
                        key={idx}
                        onClick={() => applyExample(idx)}
                        className={`w-full text-left rounded-xl border px-4 py-3 transition ${
                          activeExample === idx ? 'border-green-400 bg-green-50' : 'border-slate-200 hover:border-green-300 hover:bg-green-50'
                        }`}
                      >
                        <div className="flex items-center justify-between">
                          <span className="text-sm font-semibold text-slate-700">{ex.label}</span>
                          <span className="text-xs font-bold text-green-600 bg-green-100 px-2 py-0.5 rounded-full">Stay</span>
                        </div>
                        <p className="text-xs text-slate-400 mt-0.5">{ex.description}</p>
                        <div className="mt-2 text-xs text-slate-500 space-y-0.5">
                          <div>Intl Plan: <span className="font-medium">{ex.values.international_plan}</span></div>
                          <div>Day Charge: <span className="font-medium">${ex.values.total_day_charge}</span></div>
                          <div>Eve Min: <span className="font-medium">{ex.values.total_eve_minutes}</span></div>
                          <div>Service Calls: <span className="font-medium">{ex.values.customer_service_calls}</span></div>
                        </div>
                      </button>
                    )
                  })}
                </div>
              </div>
            </div>

          </div>

          <p className="text-center text-slate-400 text-xs mt-6">
            Decision Tree · BigML · Telecom Churn Dataset · 4IZ569 LS2026
          </p>
        </div>
      </div>
    </>
  )
}
