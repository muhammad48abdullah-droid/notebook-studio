<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Hermes Agent: From Beginner to Mastery — Orange Book Edition</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            serif: ['Fraunces', 'Georgia', 'serif'],
            sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            amberpaper: {
              50: '#FFFBF5',
              100: '#FFF4E5',
              200: '#FFE4C2',
              300: '#FFCB8E',
              400: '#FFA64D',
              500: '#F97316',
              600: '#EA580C',
              700: '#C2410C',
              800: '#9A3412',
              900: '#7C2D12',
            },
            ink: {
              900: '#1C140D',
              700: '#4A3728',
              500: '#7A624E',
              300: '#C8B4A1',
            }
          }
        }
      }
    };
  </script>
  <style>
    /* Editorial paper texture & warm amber accents */
    body {
      background-color: #FFFBF5;
      color: #1C140D;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }

    .editorial-grid {
      background-image:
        radial-gradient(circle at 12% 18%, rgba(249, 115, 22, 0.09) 0%, transparent 45%),
        radial-gradient(circle at 88% 12%, rgba(251, 191, 36, 0.14) 0%, transparent 42%),
        linear-gradient(to right, rgba(234, 88, 12, 0.04) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(234, 88, 12, 0.04) 1px, transparent 1px);
      background-size: 100% 100%, 100% 100%, 36px 36px, 36px 36px;
    }

    .book-cover-3d {
      background: linear-gradient(145deg, #FF7A1A 0%, #EA580C 52%, #9A3412 100%);
      box-shadow:
        0 24px 48px -12px rgba(154, 52, 18, 0.35),
        0 0 0 1px rgba(255, 255, 255, 0.25) inset,
        -10px 0 0 -3px #7C2D12,
        -12px 0 2px -3px rgba(0, 0, 0, 0.22);
      transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease;
    }

    .book-cover-3d:hover {
      transform: translateY(-4px) rotateY(-2deg);
      box-shadow:
        0 30px 60px -12px rgba(154, 52, 18, 0.42),
        0 0 0 1px rgba(255, 255, 255, 0.3) inset,
        -10px 0 0 -3px #7C2D12,
        -12px 0 2px -3px rgba(0, 0, 0, 0.25);
    }

    .chapter-preview-panel {
      transition: max-height 0.3s ease, opacity 0.25s ease;
    }
  </style>
</head>
<body class="editorial-grid antialiased selection:bg-amberpaper-200 selection:text-amberpaper-900">

  <!-- Sticky Top Navigation Bar -->
  <header class="sticky top-0 z-40 border-b border-amberpaper-200/90 bg-amberpaper-50/90 backdrop-blur-md">
    <div class="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-3 sm:px-6 lg:px-8">
      <a href="#top" class="flex items-center gap-3 group min-w-0">
        <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-amberpaper-600 font-mono text-sm font-semibold text-white shadow-sm group-hover:bg-amberpaper-700 transition-colors">
          OB
        </span>
        <div class="flex items-center gap-2.5 min-w-0">
          <span class="font-serif text-base sm:text-lg font-bold tracking-tight text-ink-900 truncate">
            Hermes Agent
          </span>
          <span class="hidden sm:inline-flex items-center rounded-full border border-amberpaper-300 bg-amberpaper-100 px-2.5 py-0.5 font-mono text-xs font-medium text-amberpaper-800">
            Orange Book Edition
          </span>
        </div>
      </a>

      <nav aria-label="Primary Navigation" class="hidden md:flex items-center gap-6 text-sm font-medium text-ink-700">
        <a href="#toc" class="hover:text-amberpaper-600 transition-colors py-1">Table of Contents</a>
        <a href="#architecture" class="hover:text-amberpaper-600 transition-colors py-1">About &amp; Architecture</a>
        <a href="#series" class="hover:text-amberpaper-600 transition-colors py-1">Orange Book Series</a>
      </nav>

      <div class="flex items-center gap-2 shrink-0">
        <button
          id="open-reader-btn"
          type="button"
          class="inline-flex items-center gap-1.5 rounded-xl bg-amberpaper-600 px-3.5 py-2 text-xs sm:text-sm font-semibold text-white shadow-sm hover:bg-amberpaper-700 active:scale-[0.99] transition-all cursor-pointer"
        >
          <span>Reader Mode</span>
          <span aria-hidden="true">→</span>
        </button>
      </div>
    </div>
  </header>

  <main id="top">
    <!-- Split Hero Section -->
    <section class="mx-auto max-w-6xl px-4 pt-10 pb-14 sm:px-6 lg:px-8 lg:pt-14 lg:pb-20">
      <div class="grid grid-cols-1 items-center gap-10 lg:grid-cols-12 lg:gap-12">

        <!-- Hero Left Column: Title, Tagline, Metadata & Actions -->
        <div class="lg:col-span-7 space-y-6">
          <div class="inline-flex flex-wrap items-center gap-2">
            <span class="inline-flex items-center gap-1.5 rounded-full bg-amberpaper-100 border border-amberpaper-300 px-3 py-1 text-xs font-semibold text-amberpaper-800">
              <span class="h-2 w-2 rounded-full bg-amberpaper-600"></span>
              No. 01 · Ranked by Stars
            </span>
            <span class="inline-flex items-center rounded-full bg-white/80 border border-amberpaper-200 px-3 py-1 font-mono text-xs text-ink-700">
              Hermes Agent v0.22.2
            </span>
          </div>

          <h1 class="font-serif text-4xl font-bold tracking-tight text-ink-900 sm:text-5xl lg:text-[3.35rem] lg:leading-[1.12]">
            Hermes Agent: From Beginner to Mastery
          </h1>

          <p class="text-lg sm:text-xl font-medium leading-relaxed text-amberpaper-800">
            The first AI agent born with reins out of the box—an open-source, self-improving agent framework built for real workflows.
          </p>

          <p class="text-base leading-relaxed text-ink-700 max-w-2xl">
            A practical field manual to Nous Research’s open-source Hermes Agent. Covers setup, first conversation, teaching skills, scheduled tasks, Kanban multi-agent orchestration, and OS-level security guardrails.
          </p>

          <!-- Edition Metadata Strip -->
          <div class="flex flex-wrap items-center gap-x-3 gap-y-2 rounded-2xl border border-amberpaper-200 bg-white/85 px-4 py-3 text-xs sm:text-sm font-medium text-ink-700 shadow-xs">
            <span class="font-semibold text-ink-900">122 Pages</span>
            <span class="text-amberpaper-400" aria-hidden="true">·</span>
            <span class="font-mono text-amberpaper-700">v261020</span>
            <span class="text-amberpaper-400" aria-hidden="true">·</span>
            <span>By HuaShu / Alchain</span>
            <span class="text-amberpaper-400" aria-hidden="true">·</span>
            <span class="text-amberpaper-800 font-semibold">Orange Book Series</span>
          </div>

          <!-- Primary Action Buttons -->
          <div class="flex flex-wrap items-center gap-3 pt-1">
            <a
              href="#toc"
              class="inline-flex items-center justify-center gap-2 rounded-xl bg-amberpaper-600 px-5 py-3 text-sm font-semibold text-white shadow-sm hover:bg-amberpaper-700 transition-colors"
            >
              <span>Read Online</span>
              <span aria-hidden="true">↓</span>
            </a>

            <button
              id="free-pdf-btn"
              type="button"
              class="inline-flex items-center justify-center gap-2 rounded-xl border border-amberpaper-300 bg-white px-5 py-3 text-sm font-semibold text-ink-900 hover:bg-amberpaper-100/70 transition-colors cursor-pointer"
            >
              <span>Free PDF</span>
              <span class="rounded bg-amberpaper-100 px-1.5 py-0.5 font-mono text-[11px] text-amberpaper-800">122p</span>
            </button>

            <a
              href="https://github.com/NousResearch/hermes-agent"
              target="_blank"
              rel="noopener noreferrer"
              class="inline-flex items-center justify-center gap-2 rounded-xl border border-amberpaper-200 bg-amberpaper-100/60 px-5 py-3 text-sm font-semibold text-ink-900 hover:bg-amberpaper-100 transition-colors"
            >
              <span>GitHub</span>
              <span aria-hidden="true">↗</span>
            </a>
          </div>
        </div>

        <!-- Hero Right Column: Editorial Book Cover Card -->
        <div class="lg:col-span-5 flex justify-center">
          <div class="w-full max-w-sm">
            <div class="book-cover-3d rounded-3xl p-7 text-white relative overflow-hidden">
              <div class="pointer-events-none absolute -right-10 -top-10 h-40 w-40 rounded-full bg-amberpaper-300/20 blur-xl"></div>
              <div class="pointer-events-none absolute -left-8 -bottom-8 h-36 w-36 rounded-full bg-amberpaper-900/35 blur-lg"></div>

              <div class="relative z-10 flex flex-col justify-between min-h-[380px]">
                <div class="flex items-center justify-between border-b border-white/20 pb-3.5">
                  <span class="font-mono text-xs uppercase tracking-widest text-amberpaper-100">
                    Orange Book · No. 01
                  </span>
                  <span class="rounded-full bg-white/15 px-2.5 py-0.5 font-mono text-xs text-white">
                    v261020
                  </span>
                </div>

                <div class="my-7 space-y-3">
                  <p class="font-mono text-xs uppercase tracking-wider text-amberpaper-200">
                    Nous Research Field Guide
                  </p>
                  <h2 class="font-serif text-2xl sm:text-[1.7rem] font-bold leading-snug text-white">
                    Hermes Agent: From Beginner to Mastery
                  </h2>
                  <p class="text-sm leading-relaxed text-amberpaper-100">
                    Self-improving loops, Curator brakes, three-layer memory, MCP gateways, and Kanban multi-agent orchestration.
                  </p>
                </div>

                <div class="space-y-3 border-t border-white/20 pt-4">
                  <div class="flex items-center justify-between text-xs text-amberpaper-100">
                    <span>122 Pages · 26 Chapters</span>
                    <span class="font-mono">40 Sandbox Captures</span>
                  </div>
                  <div class="flex items-center justify-between text-xs font-medium text-white">
                    <span>HuaShu · Alchain</span>
                    <span class="underline decoration-amberpaper-200/70 underline-offset-4">Orange Book Series</span>
                  </div>
                </div>
              </div>
            </div>

            <p class="mt-3 text-center text-xs text-ink-500">
              Third Edition (October 2026) · Updated for Hermes Agent v0.22.2
            </p>
          </div>
        </div>

      </div>
    </section>

    <!-- Structured Multi-Part Table of Contents with Search, Part Filter & Interactive Previews -->
    <section id="toc" class="border-t border-amberpaper-200/80 bg-white/65 py-16 sm:py-20">
      <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">

        <div class="flex flex-col justify-between gap-6 md:flex-row md:items-end mb-8">
          <div class="space-y-2 max-w-2xl">
            <span class="font-mono text-xs font-semibold uppercase tracking-wider text-amberpaper-700">
              Table of Contents · 26 Chapters
            </span>
            <h2 class="font-serif text-3xl font-bold tracking-tight text-ink-900 sm:text-4xl">
              Structured Multi-Part Syllabus
            </h2>
            <p class="text-sm sm:text-base text-ink-700">
              Click any chapter to expand an interactive preview of what you’ll build, configure, or inspect inside the isolated sandbox.
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <button
              id="expand-all-btn"
              type="button"
              class="rounded-xl border border-amberpaper-300 bg-amberpaper-50 px-3.5 py-2 text-xs font-semibold text-amberpaper-900 hover:bg-amberpaper-100 transition-colors cursor-pointer"
            >
              Expand Previews
            </button>
            <button
              id="collapse-all-btn"
              type="button"
              class="rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-50 transition-colors cursor-pointer"
            >
              Collapse All
            </button>
          </div>
        </div>

        <!-- Search & Part Filter Controls -->
        <div class="mb-8 rounded-2xl border border-amberpaper-200 bg-amberpaper-50/90 p-4 shadow-2xs">
          <div class="grid grid-cols-1 gap-4 lg:grid-cols-12 lg:items-center">
            <div class="lg:col-span-5 relative">
              <label for="chapter-search" class="sr-only">Search chapters</label>
              <input
                id="chapter-search"
                type="search"
                placeholder="Search chapters by topic, tool, memory, Kanban, MCP..."
                class="w-full rounded-xl border border-amberpaper-300 bg-white px-4 py-2.5 text-sm text-ink-900 placeholder:text-ink-500 focus:border-amberpaper-500 focus:outline-none focus:ring-2 focus:ring-amberpaper-500/20"
              />
            </div>

            <div id="part-filters" class="lg:col-span-7 flex flex-wrap items-center gap-2">
              <button
                type="button"
                data-part="all"
                class="part-filter-btn rounded-xl bg-amberpaper-600 px-3.5 py-2 text-xs font-semibold text-white shadow-2xs transition-colors cursor-pointer"
              >
                All Parts (26)
              </button>
              <button
                type="button"
                data-part="Part 1"
                class="part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer"
              >
                Part 1: Orientation
              </button>
              <button
                type="button"
                data-part="Part 2"
                class="part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer"
              >
                Part 2: Hands-On Starter
              </button>
              <button
                type="button"
                data-part="Part 3"
                class="part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer"
              >
                Part 3: Self-Improvement &amp; Memory
              </button>
              <button
                type="button"
                data-part="Part 4"
                class="part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer"
              >
                Part 4: Gateways, Kanban &amp; Security
              </button>
            </div>
          </div>

          <div class="mt-3 flex items-center justify-between text-xs text-ink-500 px-1">
            <span id="filter-status">Showing all 26 chapters across 4 parts</span>
            <button id="clear-filters-btn" type="button" class="hidden font-semibold text-amberpaper-700 hover:underline cursor-pointer">
              Reset filters
            </button>
          </div>
        </div>

        <!-- Chapters Container -->
        <div id="toc-container" class="space-y-8"></div>

        <!-- Empty Search State -->
        <div id="no-results" class="hidden rounded-2xl border border-dashed border-amberpaper-300 bg-amberpaper-50/70 p-10 text-center">
          <p class="font-serif text-lg font-semibold text-ink-900">No matching chapters found</p>
          <p class="mt-1 text-sm text-ink-700">Try searching for keywords like <span class="font-mono text-amberpaper-800">Curator</span>, <span class="font-mono text-amberpaper-800">Kanban</span>, <span class="font-mono text-amberpaper-800">memory</span>, or <span class="font-mono text-amberpaper-800">MCP</span>.</p>
        </div>
      </div>
    </section>

    <!-- About & Architecture Section -->
    <section id="architecture" class="border-t border-amberpaper-200/80 py-16 sm:py-20">
      <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">

        <div class="grid grid-cols-1 gap-10 lg:grid-cols-12 lg:items-start">
          <div class="lg:col-span-5 space-y-4">
            <span class="font-mono text-xs font-semibold uppercase tracking-wider text-amberpaper-700">
              About &amp; Architecture
            </span>
            <h2 class="font-serif text-3xl font-bold tracking-tight text-ink-900 sm:text-4xl">
              How Nous Research’s Hermes Agent Works
            </h2>
            <p class="text-sm sm:text-base leading-relaxed text-ink-700">
              Third Edition (October 2026) is aligned with <strong>Hermes Agent v0.22.2</strong> and adds five new Part 2 hands-on chapters—covering installation, first conversation, teaching skills, cron &amp; Kanban boards, and the browser dashboard—illustrated with 40 isolated sandbox captures.
            </p>
            <p class="text-sm sm:text-base leading-relaxed text-ink-700">
              Rather than treating autonomy as an unchecked loop, Hermes pairs a lean core with user-space extensions, bounded self-improvement, persistent memory tiers, and strict OS-level isolation.
            </p>

            <div class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 space-y-2.5">
              <div class="font-mono text-xs font-semibold uppercase tracking-wider text-amberpaper-700">
                Design Philosophy
              </div>
              <p class="text-sm font-medium text-ink-900">
                “A lean kernel plus user-space decoration—where the only real boundary is the operating system.”
              </p>
              <p class="text-xs text-ink-500">
                Chapters 21, 24 &amp; 25 · Architecture, OS Sandboxing &amp; Promptware Defense
              </p>
            </div>
          </div>

          <div class="lg:col-span-7 grid grid-cols-1 gap-4 sm:grid-cols-2">
            <!-- Pillar 1 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">01 · SELF-IMPROVING LOOP</span>
                <span class="text-xs font-mono text-ink-500">Ch. 09–11</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">Build, Repair &amp; Continue</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                Three coordinated engines let the agent construct new capabilities, fix broken workflows, and resume long-horizon tasks while learning what <em>not</em> to memorize.
              </p>
            </article>

            <!-- Pillar 2 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">02 · CURATOR BRAKE</span>
                <span class="text-xs font-mono text-ink-500">Ch. 06, 10</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">Brakes on Self-Evolution</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                Acts as a quality gatekeeper over <span class="font-mono text-xs bg-amberpaper-100 px-1.5 py-0.5 rounded">/learn</span> and skill updates so noisy trials, regressions, or low-signal habits do not pollute agent behavior.
              </p>
            </article>

            <!-- Pillar 3 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">03 · THREE-LAYER MEMORY</span>
                <span class="text-xs font-mono text-ink-500">Ch. 05, 12–13</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">From Goldfish to Old Friend</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                Moves beyond stateless context windows with layered recall and deterministic session search—reclaiming tasks from LLM tokens whenever non-LLM lookup is faster and cleaner.
              </p>
            </article>

            <!-- Pillar 4 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">04 · SKILLS &amp; MCP</span>
                <span class="text-xs font-mono text-ink-500">Ch. 14, 16–18</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">Open Standards &amp; ~90 Tools</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                On-demand tool exposure across nearly 90 tools, bidirectional MCP integration, reusable skill packages, and an evolving gateway spanning 20+ messaging and chat platforms.
              </p>
            </article>

            <!-- Pillar 5 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">05 · KANBAN ORCHESTRATION</span>
                <span class="text-xs font-mono text-ink-500">Ch. 07, 15, 20, 22</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">Multi-Agent Task Boards</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                Evolves from single <span class="font-mono text-xs bg-amberpaper-100 px-1.5 py-0.5 rounded">delegate_task</span> calls into Kanban boards, scheduled jobs, eight collaboration patterns, and per-card cost controls.
              </p>
            </article>

            <!-- Pillar 6 -->
            <article class="rounded-2xl border border-amberpaper-200 bg-white/90 p-5 shadow-2xs hover:border-amberpaper-400 transition-colors">
              <div class="flex items-center justify-between mb-2.5">
                <span class="font-mono text-xs font-semibold text-amberpaper-700">06 · SECURITY BOUNDARIES</span>
                <span class="text-xs font-mono text-ink-500">Ch. 23–25</span>
              </div>
              <h3 class="font-serif text-lg font-bold text-ink-900">OS Isolation &amp; Promptware</h3>
              <p class="mt-1.5 text-sm leading-relaxed text-ink-700">
                Enforces OS-level sandboxing during execution and packaging, paired with promptware defenses and full observability so autonomous runs stay auditable.
              </p>
            </article>
          </div>
        </div>

      </div>
    </section>

    <!-- Companion Titles in the Orange Book Series -->
    <section id="series" class="border-t border-amberpaper-200/80 bg-amberpaper-100/50 py-14">
      <div class="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-6">
          <div>
            <span class="font-mono text-xs font-semibold uppercase tracking-wider text-amberpaper-700">
              Also in This Series · 20 Volumes
            </span>
            <h2 class="font-serif text-2xl font-bold text-ink-900 mt-1">
              Companion Orange Book Titles
            </h2>
          </div>
          <span class="text-xs font-mono text-ink-500">AI Engineering Field Guides</span>
        </div>

        <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <div class="rounded-2xl border border-amberpaper-200 bg-white p-4">
            <span class="font-mono text-[11px] text-amberpaper-700">ORANGE BOOK</span>
            <h3 class="font-serif text-base font-bold text-ink-900 mt-1">Loop Engineering</h3>
            <p class="mt-1 text-xs text-ink-700">Designing reliable agent execution loops, state transitions, and termination guards.</p>
          </div>
          <div class="rounded-2xl border border-amberpaper-200 bg-white p-4">
            <span class="font-mono text-[11px] text-amberpaper-700">ORANGE BOOK</span>
            <h3 class="font-serif text-base font-bold text-ink-900 mt-1">Obsidian + Claude Code</h3>
            <p class="mt-1 text-xs text-ink-700">Connecting personal knowledge graphs with terminal-native coding workflows.</p>
          </div>
          <div class="rounded-2xl border border-amberpaper-200 bg-white p-4">
            <span class="font-mono text-[11px] text-amberpaper-700">ORANGE BOOK</span>
            <h3 class="font-serif text-base font-bold text-ink-900 mt-1">DeepSeek Harness</h3>
            <p class="mt-1 text-xs text-ink-700">From cold boot to teardown: inspecting model harnesses, prompts, and tool runners.</p>
          </div>
          <div class="rounded-2xl border border-amberpaper-200 bg-white p-4">
            <span class="font-mono text-[11px] text-amberpaper-700">ORANGE BOOK</span>
            <h3 class="font-serif text-base font-bold text-ink-900 mt-1">Claude Code &amp; Codex Mastery</h3>
            <p class="mt-1 text-xs text-ink-700">Practical engineering patterns for CLI coding agents and multi-step repositories.</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- Clean Editorial Footer -->
  <footer class="border-t border-amberpaper-200 bg-amberpaper-50 py-10">
    <div class="mx-auto flex max-w-6xl flex-col items-start justify-between gap-6 px-4 sm:flex-row sm:items-center sm:px-6 lg:px-8">
      <div class="space-y-1">
        <div class="flex items-center gap-2">
          <span class="font-serif text-base font-bold text-ink-900">Hermes Agent: From Beginner to Mastery</span>
          <span class="rounded bg-amberpaper-100 px-2 py-0.5 font-mono text-xs text-amberpaper-800">v261020</span>
        </div>
        <p class="text-xs sm:text-sm text-ink-700">
          By HuaShu / Alchain · Orange Book Series · Edition notes based on Hermes Agent v0.22.2 (October 2026).
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-5 text-xs sm:text-sm font-medium text-ink-700">
        <a href="#top" class="hover:text-amberpaper-600 transition-colors">Top</a>
        <a href="#toc" class="hover:text-amberpaper-600 transition-colors">Chapters</a>
        <a href="#architecture" class="hover:text-amberpaper-600 transition-colors">Architecture</a>
        <a href="https://www.huasheng.ai/orange-books/hermes-agent/" target="_blank" rel="noopener noreferrer" class="hover:text-amberpaper-600 transition-colors">
          huasheng.ai ↗
        </a>
      </div>
    </div>
  </footer>

  <!-- Interactive Reader Modal -->
  <div id="reader-modal" class="fixed inset-0 z-50 hidden items-center justify-center bg-ink-900/60 p-4 backdrop-blur-xs" role="dialog" aria-modal="true" aria-labelledby="reader-modal-title">
    <div class="flex max-h-[88vh] w-full max-w-3xl flex-col overflow-hidden rounded-3xl border border-amberpaper-200 bg-amberpaper-50 shadow-2xl">
      <div class="flex items-center justify-between border-b border-amberpaper-200 bg-white px-6 py-4">
        <div>
          <span id="reader-modal-part" class="font-mono text-xs font-semibold uppercase tracking-wider text-amberpaper-700"></span>
          <h3 id="reader-modal-title" class="font-serif text-xl font-bold text-ink-900 mt-0.5"></h3>
        </div>
        <button
          id="close-reader-btn"
          type="button"
          class="rounded-xl border border-amberpaper-200 bg-amberpaper-50 px-3 py-1.5 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 cursor-pointer"
        >
          Close ✕
        </button>
      </div>

      <div id="reader-modal-body" class="overflow-y-auto px-6 py-6 space-y-4 text-sm sm:text-base leading-relaxed text-ink-700"></div>

      <div class="flex items-center justify-between border-t border-amberpaper-200 bg-white px-6 py-3.5 text-xs">
        <button id="prev-chapter-btn" type="button" class="rounded-xl border border-amberpaper-200 px-3.5 py-2 font-semibold text-ink-700 hover:bg-amberpaper-50 cursor-pointer">
          ← Previous Chapter
        </button>
        <span id="reader-modal-counter" class="font-mono text-ink-500"></span>
        <button id="next-chapter-btn" type="button" class="rounded-xl bg-amberpaper-600 px-3.5 py-2 font-semibold text-white hover:bg-amberpaper-700 cursor-pointer">
          Next Chapter →
        </button>
      </div>
    </div>
  </div>

  <!-- Toast / Edition Notice Banner -->
  <div id="edition-toast" class="fixed bottom-5 right-5 z-50 hidden max-w-sm rounded-2xl border border-amberpaper-300 bg-ink-900 px-4 py-3 text-xs sm:text-sm text-white shadow-xl">
    <div class="flex items-start justify-between gap-3">
      <p id="edition-toast-text" class="leading-snug"></p>
      <button id="close-toast-btn" type="button" class="font-mono text-xs text-amberpaper-300 hover:text-white cursor-pointer">✕</button>
    </div>
  </div>

  <script>
    const SYLLABUS_PARTS = [
      {
        id: 'Part 1',
        title: 'Part 1 · Orientation & Mental Models',
        subtitle: 'Why Hermes Agent exists, its core design philosophy, and a fast architectural map.',
        chapters: [
          {
            num: '01',
            title: 'Meet Hermes: An Agent That Grows Its Own Capabilities',
            summary: 'Introduces Hermes Agent as a practical, self-improving agent system rather than a static prompt wrapper.',
            preview: 'Explores what makes Hermes distinct in day-to-day engineering work: persistent state, learned skills, and bounded autonomy that improves over repeated runs instead of resetting every session.'
          },
          {
            num: '02',
            title: '60-Second Panorama: One Brain, Many Faces',
            summary: 'Maps how a unified agent core connects to terminals, dashboards, and chat platforms.',
            preview: 'Walks through the top-level topology of Hermes Agent v0.22.2—showing how one reasoning loop serves interactive CLI sessions, background tasks, and multi-channel gateways.'
          },
          {
            num: '03',
            title: 'Why Nous Built This',
            summary: 'Examines the motivations behind Nous Research’s open-source agent framework and tooling.',
            preview: 'Covers the shift toward transparent, inspectable agent harnesses where developers can study memory mechanics, tool exposure, and safety boundaries firsthand.'
          }
        ]
      },
      {
        id: 'Part 2',
        title: 'Part 2 · Hands-On Starter (New in Third Edition)',
        subtitle: 'Five practical chapters with 40 isolated sandbox screenshots covering setup through the browser panel.',
        chapters: [
          {
            num: '04',
            title: 'Install It: From One Command to First Words',
            summary: 'Sets up Hermes Agent in an isolated environment and verifies your initial run.',
            preview: 'Step-by-step installation guide, environment checks, and first-boot verification captured inside an isolated sandbox so you can reproduce every step cleanly.'
          },
          {
            num: '05',
            title: 'First Conversation: Watching It Remember You',
            summary: 'Observes how Hermes captures preferences, project context, and working habits from the start.',
            preview: 'Demonstrates what happens during an initial session as notes and preferences are structured into persistent memory rather than vanishing when context fills up.'
          },
          {
            num: '06',
            title: 'Teach It a Skill: /learn, Skills & Curator',
            summary: 'Turns repeatable workflows into reusable skills while Curator checks quality.',
            preview: 'Shows how /learn captures a workflow into a reusable skill definition, and how Curator filters out noise so only reliable procedures stick.'
          },
          {
            num: '07',
            title: 'What It Does While You Sleep: Cron & Kanban',
            summary: 'Schedules recurring jobs and tracks multi-step work on a Kanban board.',
            preview: 'Covers cron-triggered routines alongside Kanban task cards so recurring checks, research tasks, and background deliverables stay organized and traceable.'
          },
          {
            num: '08',
            title: 'Browser Dashboard: Manage Everything on One Screen',
            summary: 'Uses the web dashboard to inspect sessions, tasks, skills, and live agent activity.',
            preview: 'Walks through the browser control surface—monitoring active runs, reviewing outputs, and managing workflows from a single visual panel.'
          }
        ]
      },
      {
        id: 'Part 3',
        title: 'Part 3 · Self-Improvement, Memory & Tools',
        subtitle: 'Deep dives into self-modifying engines, Curator guardrails, multi-layer memory, search, skills, and MCP.',
        chapters: [
          {
            num: '09',
            title: 'Build, Repair & Continue: Three Self-Improvement Engines',
            summary: 'Breaks down the three engines that create new capabilities, fix failures, and resume work.',
            preview: 'Examines how Hermes separates building new tools/skills, diagnosing and repairing broken steps, and continuing multi-stage tasks across interruptions.'
          },
          {
            num: '10',
            title: 'Curator: Putting Brakes on Self-Evolution',
            summary: 'Prevents runaway self-edits, low-quality skills, and drift in agent behavior.',
            preview: 'Explains why uncurated self-modification degrades agents over time and how Curator enforces review, pruning, and quality standards before changes settle.'
          },
          {
            num: '11',
            title: 'The Most Important Thing to Learn Is “What Not to Learn”',
            summary: 'Focuses on selectivity, signal-to-noise discipline, and avoiding memory bloat.',
            preview: 'Discusses one-off edge cases, temporary workarounds, and noisy logs—and why keeping memory selective keeps future reasoning sharp.'
          },
          {
            num: '12',
            title: 'Three-Layer Memory: From Goldfish to Old Friend',
            summary: 'Details the three-tier memory architecture that gives continuity across sessions.',
            preview: 'Compares short-lived context with layered working, episodic, and durable memory tiers so Hermes retains context without stuffing every prompt.'
          },
          {
            num: '13',
            title: 'Session Search: Reclaiming Work That Shouldn’t Use an LLM',
            summary: 'Uses deterministic search over past sessions to save tokens, latency, and errors.',
            preview: 'Shows how indexing and querying past session history lets the system retrieve exact facts, commands, and logs directly instead of spending LLM reasoning on retrieval.'
          },
          {
            num: '14',
            title: 'Skill System & Open Standards Dividend',
            summary: 'Structures skills around open conventions for portability and composability.',
            preview: 'Explores how standardized skill files and clear instructions let capabilities stay modular, readable, and easy to share or version-control.'
          },
          {
            num: '15',
            title: 'One Agent Commanding a Crowd of Agents',
            summary: 'Coordinates sub-agents and parallel workers under a primary orchestrator.',
            preview: 'Covers task decomposition, role assignment, and result synthesis when a lead agent fans out subtasks to specialized workers.'
          },
          {
            num: '16',
            title: 'Nearly 90 Tools & On-Demand Exposure',
            summary: 'Manages a broad toolset (~90 tools) without overwhelming context or tool selection.',
            preview: 'Explains why exposing 90 tools all at once hurts accuracy and latency, and how on-demand disclosure keeps relevant tools available when needed.'
          },
          {
            num: '17',
            title: 'Two Directions of MCP',
            summary: 'Covers both consuming external MCP servers and exposing capabilities via MCP.',
            preview: 'Looks at MCP from both sides: connecting Hermes to external data/tool servers and turning Hermes capabilities into services other clients can call.'
          }
        ]
      },
      {
        id: 'Part 4',
        title: 'Part 4 · Gateways, Kanban, Deployment & Security',
        subtitle: 'Multi-platform gateways, Kanban collaboration modes, cost control, packaging, and OS-level defense.',
        chapters: [
          {
            num: '18',
            title: '20+ Platforms & a Self-Growing Gateway',
            summary: 'Connects chat and messaging platforms while adapting gateway capabilities over time.',
            preview: 'Reviews how the gateway bridges 20+ messaging and collaboration platforms into the agent runtime with consistent session routing.'
          },
          {
            num: '19',
            title: 'Three Ways to Talk to It',
            summary: 'Contrasts interactive chat, command-driven workflows, and asynchronous task triggers.',
            preview: 'Breaks down the three primary interaction modes so you can pick the right interface for quick debugging, structured commands, or hands-off runs.'
          },
          {
            num: '20',
            title: 'From delegate_task to a Kanban Platform',
            summary: 'Scales from single function-level delegation to visible board-based task management.',
            preview: 'Traces how delegation evolves into a Kanban workflow where tasks, dependencies, statuses, and agent assignments remain visible to humans.'
          },
          {
            num: '21',
            title: 'Lean Kernel + User-Space Decoration',
            summary: 'Keeps the core runtime minimal while layering rich workflows in user space.',
            preview: 'Highlights the architectural split between a focused execution kernel and extensible user-space skills, boards, and integrations.'
          },
          {
            num: '22',
            title: 'Eight Collaboration Patterns & Per-Card Cost Control',
            summary: 'Applies eight multi-agent patterns with explicit token/cost budgets per Kanban card.',
            preview: 'Details eight coordination patterns (such as review loops, split research, and sequential pipelines) paired with card-level cost tracking.'
          },
          {
            num: '23',
            title: 'Deployment: From Issuing Commands to Shipping Packages',
            summary: 'Moves from ad-hoc CLI commands to repeatable builds and distributable packages.',
            preview: 'Covers packaging environments, configuration bundles, and reproducible deployments so setups can be shared or promoted reliably.'
          },
          {
            num: '24',
            title: 'The Only Real Boundary Is the Operating System',
            summary: 'Anchors sandboxing, filesystem access, and process isolation at the OS layer.',
            preview: 'Examines why prompt instructions alone are not a security perimeter, and how OS-level isolation protects host resources during execution.'
          },
          {
            num: '25',
            title: 'Promptware Defense & Observability',
            summary: 'Defends against untrusted inputs/promptware while keeping traces and metrics visible.',
            preview: 'Pairs untrusted-content defenses and permission checks with end-to-end observability so every tool call and state change can be audited.'
          },
          {
            num: '26',
            title: 'How Far Can Self-Improving Agents Go?',
            summary: 'Reflects on long-term capabilities, human oversight, and realistic limits.',
            preview: 'Concludes the edition by weighing what self-improving agents can realistically master next—and where human judgment and verification remain essential.'
          }
        ]
      }
    ];

    const ALL_CHAPTERS = SYLLABUS_PARTS.flatMap((part) =>
      part.chapters.map((ch) => ({
        ...ch,
        partId: part.id,
        partTitle: part.title
      }))
    );

    let activePart = 'all';
    let searchQuery = '';
    const expandedSet = new Set(['01', '06', '12', '20']);
    let modalIndex = 0;

    const tocContainer = document.getElementById('toc-container');
    const noResultsEl = document.getElementById('no-results');
    const filterStatusEl = document.getElementById('filter-status');
    const clearFiltersBtn = document.getElementById('clear-filters-btn');
    const searchInput = document.getElementById('chapter-search');

    function matchesFilter(ch) {
      const partOk = activePart === 'all' || ch.partId === activePart;
      if (!partOk) return false;
      const q = searchQuery.trim().toLowerCase();
      if (!q) return true;
      return (
        ch.num.toLowerCase().includes(q) ||
        ch.title.toLowerCase().includes(q) ||
        ch.summary.toLowerCase().includes(q) ||
        ch.preview.toLowerCase().includes(q) ||
        ch.partTitle.toLowerCase().includes(q)
      );
    }

    function renderTOC() {
      tocContainer.innerHTML = '';
      let visibleCount = 0;

      SYLLABUS_PARTS.forEach((part) => {
        const filteredChapters = part.chapters.filter(matchesFilter);
        if (filteredChapters.length === 0) return;

        visibleCount += filteredChapters.length;

        const partSection = document.createElement('div');
        partSection.className = 'space-y-3';

        const partHeader = document.createElement('div');
        partHeader.className = 'flex flex-col sm:flex-row sm:items-baseline justify-between gap-1 border-b border-amberpaper-200 pb-2.5';
        partHeader.innerHTML = `
          <div>
            <h3 class="font-serif text-xl font-bold text-ink-900">${part.title}</h3>
            <p class="text-xs sm:text-sm text-ink-700 mt-0.5">${part.subtitle}</p>
          </div>
          <span class="font-mono text-xs text-ink-500 shrink-0">${filteredChapters.length} ${filteredChapters.length === 1 ? 'chapter' : 'chapters'}</span>
        `;
        partSection.appendChild(partHeader);

        const listEl = document.createElement('div');
        listEl.className = 'grid grid-cols-1 gap-3';

        filteredChapters.forEach((ch) => {
          const isExpanded = expandedSet.has(ch.num);
          const globalIdx = ALL_CHAPTERS.findIndex((item) => item.num === ch.num);

          const card = document.createElement('div');
          card.className = `rounded-2xl border transition-all ${
            isExpanded
              ? 'border-amberpaper-400 bg-amberpaper-50/90 shadow-xs'
              : 'border-amberpaper-200 bg-white hover:border-amberpaper-300'
          }`;

          card.innerHTML = `
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-4 sm:px-5">
              <button
                type="button"
                data-toggle-num="${ch.num}"
                aria-expanded="${isExpanded}"
                class="flex items-start sm:items-center gap-3.5 text-left flex-1 cursor-pointer group"
              >
                <span class="inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-amberpaper-100 border border-amberpaper-200 font-mono text-xs font-semibold text-amberpaper-800 group-hover:bg-amberpaper-600 group-hover:text-white group-hover:border-amberpaper-600 transition-colors">
                  ${ch.num}
                </span>
                <div class="min-w-0">
                  <div class="font-semibold text-sm sm:text-base text-ink-900 group-hover:text-amberpaper-700 transition-colors">
                    ${ch.title}
                  </div>
                  <div class="text-xs sm:text-sm text-ink-700 mt-0.5">
                    ${ch.summary}
                  </div>
                </div>
              </button>

              <div class="flex items-center gap-2 self-end sm:self-center shrink-0">
                <button
                  type="button"
                  data-open-idx="${globalIdx}"
                  class="rounded-lg border border-amberpaper-200 bg-amberpaper-50 px-2.5 py-1.5 text-xs font-medium text-amberpaper-900 hover:bg-amberpaper-100 transition-colors cursor-pointer"
                >
                  Read excerpt
                </button>
                <button
                  type="button"
                  data-toggle-num="${ch.num}"
                  aria-label="Toggle chapter preview"
                  class="inline-flex h-8 w-8 items-center justify-center rounded-lg border border-amberpaper-200 bg-white text-xs font-mono text-ink-700 hover:bg-amberpaper-50 transition-colors cursor-pointer"
                >
                  ${isExpanded ? '−' : '+'}
                </button>
              </div>
            </div>

            <div class="chapter-preview-panel ${isExpanded ? 'block' : 'hidden'} border-t border-amberpaper-200/80 bg-white/80 px-5 py-3.5 rounded-b-2xl">
              <div class="flex items-center gap-2 font-mono text-[11px] uppercase tracking-wider text-amberpaper-700 mb-1">
                <span>Chapter Preview</span>
                <span>·</span>
                <span>${ch.partId}</span>
              </div>
              <p class="text-xs sm:text-sm leading-relaxed text-ink-700">
                ${ch.preview}
              </p>
            </div>
          `;

          listEl.appendChild(card);
        });

        partSection.appendChild(listEl);
        tocContainer.appendChild(partSection);
      });

      noResultsEl.classList.toggle('hidden', visibleCount > 0);
      const hasActiveFilter = activePart !== 'all' || searchQuery.trim() !== '';
      clearFiltersBtn.classList.toggle('hidden', !hasActiveFilter);

      if (!hasActiveFilter) {
        filterStatusEl.textContent = 'Showing all 26 chapters across 4 parts';
      } else {
        filterStatusEl.textContent = `Showing ${visibleCount} of 26 chapters${activePart !== 'all' ? ` in ${activePart}` : ''}${searchQuery.trim() ? ` matching “${searchQuery.trim()}”` : ''}`;
      }
    }

    // Event delegation for preview toggles and reader modal triggers
    tocContainer.addEventListener('click', (event) => {
      const toggleBtn = event.target.closest('[data-toggle-num]');
      if (toggleBtn) {
        const num = toggleBtn.getAttribute('data-toggle-num');
        if (expandedSet.has(num)) {
          expandedSet.delete(num);
        } else {
          expandedSet.add(num);
        }
        renderTOC();
        return;
      }

      const readerBtn = event.target.closest('[data-open-idx]');
      if (readerBtn) {
        const idx = Number(readerBtn.getAttribute('data-open-idx'));
        openReaderModal(idx);
      }
    });

    // Part filter buttons
    document.querySelectorAll('.part-filter-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        activePart = btn.getAttribute('data-part');
        document.querySelectorAll('.part-filter-btn').forEach((b) => {
          const isSelected = b.getAttribute('data-part') === activePart;
          b.className = isSelected
            ? 'part-filter-btn rounded-xl bg-amberpaper-600 px-3.5 py-2 text-xs font-semibold text-white shadow-2xs transition-colors cursor-pointer'
            : 'part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer';
        });
        renderTOC();
      });
    });

    // Search input
    searchInput.addEventListener('input', (e) => {
      searchQuery = e.target.value;
      renderTOC();
    });

    // Clear filters
    clearFiltersBtn.addEventListener('click', () => {
      activePart = 'all';
      searchQuery = '';
      searchInput.value = '';
      document.querySelectorAll('.part-filter-btn').forEach((b) => {
        const isAll = b.getAttribute('data-part') === 'all';
        b.className = isAll
          ? 'part-filter-btn rounded-xl bg-amberpaper-600 px-3.5 py-2 text-xs font-semibold text-white shadow-2xs transition-colors cursor-pointer'
          : 'part-filter-btn rounded-xl border border-amberpaper-200 bg-white px-3.5 py-2 text-xs font-semibold text-ink-700 hover:bg-amberpaper-100 transition-colors cursor-pointer';
      });
      renderTOC();
    });

    // Expand / Collapse all visible chapters
    document.getElementById('expand-all-btn').addEventListener('click', () => {
      ALL_CHAPTERS.filter(matchesFilter).forEach((ch) => expandedSet.add(ch.num));
      renderTOC();
    });

    document.getElementById('collapse-all-btn').addEventListener('click', () => {
      ALL_CHAPTERS.filter(matchesFilter).forEach((ch) => expandedSet.delete(ch.num));
      renderTOC();
    });

    // Reader Modal Logic
    const readerModal = document.getElementById('reader-modal');
    const readerPartEl = document.getElementById('reader-modal-part');
    const readerTitleEl = document.getElementById('reader-modal-title');
    const readerBodyEl = document.getElementById('reader-modal-body');
    const readerCounterEl = document.getElementById('reader-modal-counter');
    const prevChapterBtn = document.getElementById('prev-chapter-btn');
    const nextChapterBtn = document.getElementById('next-chapter-btn');

    function openReaderModal(index) {
      modalIndex = Math.max(0, Math.min(ALL_CHAPTERS.length - 1, index));
      const ch = ALL_CHAPTERS[modalIndex];

      readerPartEl.textContent = `${ch.partTitle} · Chapter ${ch.num}`;
      readerTitleEl.textContent = ch.title;
      readerCounterEl.textContent = `Chapter ${modalIndex + 1} of ${ALL_CHAPTERS.length}`;

      readerBodyEl.innerHTML = `
        <div class="rounded-2xl border border-amberpaper-200 bg-amberpaper-100/70 p-4 text-sm font-medium text-amberpaper-900">
          ${ch.summary}
        </div>
        <p>${ch.preview}</p>
        <p class="text-xs text-ink-500 border-t border-amberpaper-200 pt-3">
          Source edition: Hermes Agent: From Beginner to Mastery (122 Pages · v261020 · By HuaShu / Alchain · Orange Book Series · Based on Hermes Agent v0.22.2).
        </p>
      `;

      prevChapterBtn.disabled = modalIndex === 0;
      nextChapterBtn.disabled = modalIndex === ALL_CHAPTERS.length - 1;
      prevChapterBtn.classList.toggle('opacity-40', modalIndex === 0);
      nextChapterBtn.classList.toggle('opacity-40', modalIndex === ALL_CHAPTERS.length - 1);

      readerModal.classList.remove('hidden');
      readerModal.classList.add('flex');
    }

    function closeReaderModal() {
      readerModal.classList.add('hidden');
      readerModal.classList.remove('flex');
    }

    document.getElementById('open-reader-btn').addEventListener('click', () => openReaderModal(0));
    document.getElementById('close-reader-btn').addEventListener('click', closeReaderModal);
    prevChapterBtn.addEventListener('click', () => openReaderModal(modalIndex - 1));
    nextChapterBtn.addEventListener('click', () => openReaderModal(modalIndex + 1));

    readerModal.addEventListener('click', (e) => {
      if (e.target === readerModal) closeReaderModal();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && !readerModal.classList.contains('hidden')) {
        closeReaderModal();
      }
    });

    // Free PDF Notice Toast
    const toastEl = document.getElementById('edition-toast');
    const toastTextEl = document.getElementById('edition-toast-text');
    let toastTimer = null;

    function showToast(message) {
      toastTextEl.textContent = message;
      toastEl.classList.remove('hidden');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => {
        toastEl.classList.add('hidden');
      }, 4500);
    }

    document.getElementById('free-pdf-btn').addEventListener('click', () => {
      showToast('Free PDF (122 Pages · v261020) is distributed via HuaShu’s official Orange Book release channel on huasheng.ai.');
    });

    document.getElementById('close-toast-btn').addEventListener('click', () => {
      toastEl.classList.add('hidden');
    });

    // Initial render
    renderTOC();
  </script>
</body>
</html>
