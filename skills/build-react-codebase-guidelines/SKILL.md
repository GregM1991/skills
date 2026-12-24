---
name: build-react-codebase-guidelines
description: Implement React and TypeScript features, choose component and state boundaries, or organise frontend hooks, dependencies and files.
---

# React implementation

Start with the user action, data, permissions and visible outcomes. Check the project's conventions, routing, existing components, scripts and TypeScript settings. Keep the feature's UI, state, validation, styles and tests together. Extract shared code when a second use shows the same concept. Prefer explicit imports or a narrow public index.

## State and rendering

- Put UI state with its owner. Lift shared state to the nearest common parent. Use context for scoped reads and a store for independent readers and writers across features or routes.
- Keep server data in the query layer. Derive values during render. Use refs for mutable values that do not affect rendering.
- Use a component for markup, a plain function for calculations and a hook for React state, context, subscriptions or lifecycle. If a hook uses refs and callbacks only to implement a store, move the value, listeners and timers into a plain factory. Bind it with `useSyncExternalStore`.
- Split components by responsibility. Give them narrow, domain-named props. Use named conditions or early returns. List keys must survive reordering, insertion and deletion.
- Split context by update frequency. Memoize expensive work and identities that affect consumers, effects or memoized children. Check default objects, arrays and callbacks for needless identity changes.

## External boundaries

Prefer the framework's data loading. Use effects for external synchronization. Include all dependencies and clean up observers, subscriptions, timers and stale requests. Reshape the effect before considering a documented exception to hook lint rules.

Keep unstable APIs behind local adapters that tests can replace. Narrow unknown and nullable input there. Document any unavoidable type escape at the boundary. Use built-ins and existing packages first. Weigh a new library's benefit against bundle size, maintenance, compatibility, types and security.

## Acceptance

Cover applicable loading, empty, success, error, disabled and pending states. Use discriminated unions where combinations matter. Check labels, roles, keyboard access, focus, associated errors and announcements. Test user behaviour and caller contracts. Inspect critical flows when visuals, interaction or accessibility change. Run project formatting, lint, types and relevant tests.
