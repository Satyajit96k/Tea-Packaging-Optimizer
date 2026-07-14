# Theme Support Configuration

The platform supports Light, Dark, and System display modes using the `next-themes` package and Tailwind CSS variables.

---

## 🎨 Theme Variables & Token Mappings

Tailwind colors map to CSS variables defined in `src/app/globals.css`. The system toggles these classes when the root `html` tag changes.

| Tailwind Color Token | CSS Variable (Light Theme) | CSS Variable (Dark Theme) | Applied UI Role |
|:---|:---|:---|:---|
| `bg-background` | `#F8F9FA` (Slate Grey tint) | `#020617` (Deep Slate Black) | Page canvas |
| `bg-surface` | `#FFFFFF` (Pure White) | `#1E293B` (Slate Grey Card) | Card backgrounds |
| `text-text-main` | `#0F172A` (Slate 900) | `#E2E8F0` (Slate 200) | Main copy |
| `text-text-muted` | `#64748B` (Slate 500) | `#94A3B8` (Slate 400) | Secondary labels |
| `border-border` | `#E2E8F0` (Slate 200) | `#334155` (Slate 700) | Separator lines |

---

## ⚙️ Layout Theme Wrapper

Themes are wrapped at the root segment level in `src/app/layout.tsx`:

```typescript
import { ThemeProvider } from "next-themes";

export default function RootLayout({ children }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem>
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
```
*Note: `suppressHydrationWarning` is added to prevent Next.js server-side hydration mismatches caused by theme detection script injections.*
