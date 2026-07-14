# Shell Layout & Shell Navigation

This document outlines the frame scaffolding and shell layout structure shared by dashboard routes.

---

## 📐 Shell Frame Wireframe

The workspace is split into a static, left-docked Sidebar navigation block and a scrollable Main content region:

```text
┌────────────────────────────────────────────────────────┐
│ Logo / Brand Block                        [User Profile]│
├─────────────────┬──────────────────────────────────────┤
│                 │                                      │
│  Sidebar        │  Main Content Area                   │
│  [Dashboard]    │  (Scrollable, compact paddings)      │
│  [Simulate]     │                                      │
│  [History]      │                                      │
│  [Comparison]   │                                      │
│  [Settings]     │                                      │
│                 │                                      │
└─────────────────┴──────────────────────────────────────┘
```

### 1. Left-Docked Sidebar (`Sidebar`)
- Hidden on mobile (`hidden md:flex`), replaced by an overlay Drawer component on smaller viewports.
- Uses **Deep Forest Green** background (`bg-[#1E3D2F]`) to establish institutional stability and organic tea association.
- Features standard text links with clear active state overrides:
  - **Active State:** Highlights using `bg-white/15` (rather than glowing backgrounds or neon gradients) with `text-white`.
  - **Inactive State:** Lowers opacity to `text-white/60` and switches to hover values of `hover:bg-white/5`.

### 2. Main Content Canvas (`Main`)
- Implements a neutral light background (`bg-[#F8F9FA]`) simulating a crisp, desktop B2B workspace.
- Enforces compact layout spacing (`p-4 lg:p-6`) to guarantee maximum telemetry data density and keep key parameters visible without unnecessary vertical scrolling.
