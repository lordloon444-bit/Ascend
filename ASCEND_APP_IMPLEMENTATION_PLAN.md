# ASCEND — Native iOS Application, Interactive Widgets & Local-First Cloud Synchronization

## PROJECT OBJECTIVE

Convert my existing ASCEND personal dashboard into a fully functional, polished native iOS application while preserving the existing website, features, personal data, visual identity and synchronization functionality.

The application is initially intended for private personal use, but its architecture must support a future public App Store release without requiring a fundamental rewrite.

I already have a separate Flight App project using Expo. You may inspect that project's configuration as a reference for my development environment, but do not modify it.

I am working on Windows and will test the application on my physical iPhone.

Work autonomously wherever possible. Do not stop unnecessarily or deliver incomplete implementations, placeholders, mock functionality or unfinished screens.

# PHASE 0 — RESEARCH AND SKILL INSTALLATION

Before writing any application code, install the relevant Codex agent skills required for this project.

Use the official Codex skill installer wherever appropriate.

Official installer:
https://github.com/openai/skills/tree/main/skills/.system/skill-installer

Official skill repository:
https://github.com/openai/skills

## 0.1 Official Expo skills

Sources:

https://github.com/expo/skills

https://docs.expo.dev/skills/

Install all relevant skills from the official Expo collection, including:

- expo-overview
- expo-web-to-native
- expo-project-structure
- expo-native-ui
- expo-design-system
- expo-animation
- expo-ui
- expo-router
- expo-data-fetching
- expo-module
- expo-examples
- expo-dom
- expo-dev-client
- eas-app-stores

Also discover and install any additional current official Expo skills specifically relevant to:

- Widget development
- EAS Build
- Internal distribution
- Development builds
- SDK upgrades
- Native iOS extensions
- Local persistence
- Application testing
- CI/CD and build automation

Verify all skill names against the current repository. Skills may have been renamed, moved or superseded.

Use the official installation instructions, the Codex skill installer or the supported skills CLI, depending on which method is currently recommended and compatible with this environment.

Do not blindly execute outdated installation commands.

## 0.2 Native iOS and Swift skills

Inspect the following skill repository:

https://github.com/dpearson2699/swift-ios-skills

Install the relevant skills covering:

- WidgetKit
- App Intents
- SwiftUI
- Swift architecture
- Swift concurrency
- Swift security
- Background processing
- iOS networking
- iOS accessibility
- Swift testing
- App Store review
- Native iOS performance
- Native data persistence
- ActivityKit, if relevant

Discover the exact current skill identifiers and paths before installation.

Inspect the source code and instructions of third-party skills before installing them. Avoid untrusted scripts, unnecessary permissions, conflicting instructions and duplicate skills.

## 0.3 Additional skill discovery

Research whether additional trustworthy, maintained skills would materially improve this project, particularly in the following areas:

- React Native
- TypeScript
- Mobile UI/UX
- Premium glassmorphism
- SQLite
- Offline-first architecture
- GitHub REST API
- Synchronization and conflict resolution
- Secure authentication
- Automated testing
- Mobile application security
- Accessibility
- Performance optimization

Install additional skills only if they provide genuine value beyond the skills already installed.

Prioritize official sources and reputable maintainers.

## 0.4 Required technical documentation

Use the latest official documentation rather than relying on potentially outdated assumptions.

Primary references:

Expo:
https://docs.expo.dev/

Expo agent skills:
https://docs.expo.dev/skills/

Expo widgets:
https://docs.expo.dev/versions/latest/sdk/widgets/

Expo SQLite:
https://docs.expo.dev/versions/latest/sdk/sqlite/

Expo SecureStore:
https://docs.expo.dev/versions/latest/sdk/securestore/

Expo Router:
https://docs.expo.dev/router/introduction/

Expo development builds:
https://docs.expo.dev/develop/development-builds/introduction/

EAS Build:
https://docs.expo.dev/build/introduction/

EAS internal distribution:
https://docs.expo.dev/build/internal-distribution/

Apple WidgetKit:
https://developer.apple.com/documentation/widgetkit

Apple interactive widgets:
https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities

Apple widget design guidelines:
https://developer.apple.com/design/human-interface-guidelines/widgets

Apple App Intents:
https://developer.apple.com/documentation/appintents

Apple App Groups:
https://developer.apple.com/documentation/xcode/configuring-app-groups

GitHub REST API:
https://docs.github.com/en/rest

## 0.5 MANDATORY STOP AND RESTART CHECKPOINT

During Phase 0, do not start implementing the application.

Complete the skill installations and verify that the relevant skill files exist in the correct Codex skill directories.

Create a persistent project handoff document containing:

- The complete project specification from this prompt.
- Every installed skill and its source.
- Installation results.
- Any installation failures.
- Technical references.
- The remaining implementation phases.
- Instructions for resuming the project.
- The current project status.

Save this as `ASCEND_APP_IMPLEMENTATION_PLAN.md` in the workspace without modifying the existing website's runtime functionality.

Once installation is completed, report the installation results and end your response with:

**Skill installation is complete. Please restart the Codex app. After restarting, return to this project and type "Continue". I will then begin implementing the ASCEND iOS application.**

If any required skills could not be installed, explicitly report this instead of falsely claiming complete success.

STOP at this checkpoint.

Do not proceed to Phase 1 until I restart Codex and instruct you to continue.

# PHASE 1 — EXISTING PROJECT AUDIT

After I restart Codex and say "Continue", load the installed skills and the saved implementation plan.

Inspect my complete existing ASCEND project.

Understand all existing:

- Screens and pages
- Features
- Components
- Styling
- Animations
- Navigation
- Assets
- Data models
- Local storage mechanisms
- GitHub synchronization
- Repository configuration
- Daily tracker logic
- Fitness tracker logic
- Food tracking logic
- Journal functionality
- Goal tracking
- Vision board
- Affirmations
- Settings
- Notifications
- Recurring tasks
- Historical data

Identify reusable business logic and existing data formats.

Do not assume that the existing project matches the descriptions in this prompt exactly. Inspect the actual source code and use it as the authoritative reference.

Inspect the Flight App configuration if available and relevant, particularly its Expo setup, but never modify that project.

Create a detailed implementation roadmap and then proceed directly with implementation.

# PHASE 2 — PROJECT STRUCTURE

Maintain three separate projects or repositories:

## ASCEND

The existing web dashboard.

Preserve its functionality, design, existing deployment and GitHub Pages compatibility.

Do not redesign, overwrite or replace the existing website.

## ASCEND-App

The new standalone iOS application.

Create a separate project directory and prepare it for a separate private GitHub repository.

Use:

- React Native
- Expo
- TypeScript
- Expo Router
- A currently supported and stable Expo SDK
- Native iOS integrations where required
- Expo development builds
- EAS Build
- Native widget extensions

Choose the exact versions based on current compatibility and official documentation.

Do not unnecessarily upgrade dependencies in my other projects.

## ASCEND-Data

My existing private GitHub data repository.

This remains my personal optional cloud storage and synchronization destination.

The desktop website and mobile application must remain compatible with the same data.

Never delete, overwrite, corrupt or restructure my existing personal data without an explicitly reviewed migration plan.

Use isolated test repositories and fixtures during development. Do not perform destructive synchronization testing against my real data.

# PHASE 3 — COMPLETE NATIVE APPLICATION

Build ASCEND as a proper native mobile application rather than simply embedding the existing website inside a fullscreen WebView.

Reuse existing business logic, assets and components where appropriate.

Preserve every existing feature.

The Daily Tracker must remain the default homepage.

At minimum, reproduce all existing functionality relating to:

- Daily Tracker
- To-do lists
- Recurring tasks
- Task completion history
- Automatic task recurrence
- Fitness tracking
- Workout history
- Exercise progression
- Food and calorie tracking
- Macronutrient tracking
- Journal
- Goal Tracker
- Vision Board
- Daily Affirmations
- Notifications
- Settings
- Backup and synchronization

If any listed feature does not yet exist in the website, implement it as a new feature in the mobile application while maintaining compatibility with existing data.

Do not remove features because they are inconvenient to implement on mobile.

# PHASE 4 — VISUAL DESIGN

Preserve the established ASCEND visual identity.

The application should look like a premium, professionally developed iOS application.

Design requirements:

- Premium glassmorphism.
- Realistic translucent frosted-glass surfaces.
- Elegant glass borders.
- Subtle reflections and highlights.
- Layered visual depth.
- Smooth blur effects.
- Refined gradients.
- Carefully balanced spacing.
- High-quality typography.
- Smooth animations.
- Native-feeling scrolling.
- Fluid screen transitions.
- Polished interactive controls.
- Subtle haptic feedback.
- Consistent design tokens.
- Appropriate safe-area handling.
- Responsive layouts for modern iPhones.
- Proper keyboard handling.
- No clipping, overlapping or nested scrolling problems.

Adapt desktop navigation into an intuitive mobile navigation system without sacrificing access to any existing features.

Use native iOS visual effects where appropriate, including current Apple glass treatments when compatible with the ASCEND identity.

Avoid generic template aesthetics, unnecessary decorative slogans, redundant headings and excessive visual clutter.

The existing dashboard is the primary visual reference. Do not invent an unrelated design language.

# PHASE 5 — LOCAL-FIRST DATA ARCHITECTURE

The application must be completely usable without internet access, a GitHub account or a mandatory registration process.

## 5.1 Local storage

Use a persistent local SQLite database or an equivalently robust native persistence architecture.

All user-generated data must automatically be saved locally.

This includes:

- Daily tasks and completion states
- Task history
- Recurring task settings
- Food entries
- Calories
- Macronutrients
- Saved meals
- Workout history
- Exercise data
- Goals
- Journal entries
- Affirmations
- Vision board information
- Application settings
- User preferences

Store images and large files in an appropriate local filesystem structure rather than unnecessarily encoding them into database records.

Implement:

- Database migrations
- Transactional writes
- Stable record identifiers
- Data validation
- Automatic saving
- Crash-resistant persistence
- Backup and restore functionality
- Schema versioning
- Protection against accidental data loss

Data must survive application restarts, device restarts and normal application updates.

The application must not depend on GitHub being available.

## 5.2 Modular storage providers

Design the data layer so that cloud providers can be added later without rewriting the application.

Separate:

- Local storage
- Cloud storage providers
- Authentication
- Synchronization
- Conflict resolution
- Data serialization
- File management
- Application business logic

GitHub should be the first optional cloud provider.

Future providers could include:

- iCloud
- Supabase
- Firebase
- Other user-controlled storage providers

Do not implement these additional providers yet unless technically necessary. Simply ensure that the architecture supports future integration.

# PHASE 6 — OPTIONAL GITHUB CLOUD SYNCHRONIZATION

Implement optional GitHub-based cloud backup and bidirectional synchronization.

By default:

- Local storage is enabled.
- GitHub synchronization is disabled.
- No account is required.
- Every feature works offline.
- No user data is uploaded without explicit configuration.

Users may optionally connect their own private GitHub repository.

For my personal setup, I must be able to connect the existing ASCEND-Data repository.

## 6.1 Authentication

Implement a secure setup process suitable for personal use and a potential future public release.

Support appropriately scoped GitHub authentication.

For personal use, allow a fine-grained personal access token with access restricted to the selected data repository.

Investigate an appropriate GitHub OAuth or GitHub App authentication flow for future public distribution.

Store credentials securely using iOS Keychain-compatible storage, such as Expo SecureStore where appropriate.

Never:

- Hardcode personal access tokens.
- Commit credentials to GitHub.
- Include secrets in source code.
- Expose tokens in logs.
- Bundle private credentials in the application.
- Require users to share my repository.
- Upload personal data to public repositories by default.

## 6.2 Synchronization

Implement reliable synchronization between:

- Local mobile storage
- My existing ASCEND desktop dashboard
- My existing ASCEND-Data repository

Synchronization must support:

- Automatic upload of local changes
- Automatic download of remote changes
- Initial data import
- Offline change queues
- Retry mechanisms
- Network failure handling
- Conflict detection
- Conflict resolution
- Record-level merging
- Deletion tracking
- Synchronization timestamps
- Duplicate prevention
- GitHub API rate-limit handling
- Incremental synchronization
- Manual synchronization
- Recovery from interrupted operations

Avoid unnecessary GitHub commits.

Do not overwrite an entire remote data file with stale local information.

Ensure that task completion changes made through widgets are included in the synchronization system.

Respect iOS background execution restrictions. Do not claim guaranteed real-time background synchronization.

Synchronize opportunistically when appropriate, including application launch, foreground activation, local changes and permitted background execution.

## 6.3 Storage and synchronization settings

Create a polished settings section containing:

- Local storage status
- Local storage usage
- GitHub synchronization toggle
- Authentication status
- Connected repository
- Last successful synchronization
- Pending changes
- Synchronization errors
- Automatic synchronization settings
- Sync now
- Export backup
- Import backup
- Restore backup
- Disconnect repository

Disconnecting GitHub must not delete local data.

When connecting an existing repository, provide safe initial import and merge options rather than automatically overwriting either data source.

## 6.4 Privacy

Personal data may include sensitive journal, fitness and nutritional information.

Document the privacy implications of storing this information in GitHub.

Support encrypted backup exports.

Investigate optional end-to-end encryption for GitHub synchronization without breaking compatibility with the existing desktop dashboard.

Never silently change the existing repository format in a way that prevents the website from reading it.

# PHASE 7 — NATIVE IOS WIDGET SYSTEM

Implement actual native iOS widgets that appear in the iOS widget gallery and can be installed on the home screen and lock screen.

These must not be simulated widgets inside the application.

Use the official `expo-widgets` package if its current stable version supports the required functionality.

If necessary, supplement or replace specific widget functionality using:

- SwiftUI
- WidgetKit
- App Intents
- Native iOS widget extensions
- App Groups
- Expo native modules
- Expo config plugins

Prefer the simplest reliable approach that fulfills the complete requirements.

Do not sacrifice required widget functionality simply to avoid writing native Swift code.

## 7.1 Shared widget data

The application and its widget extensions must have access to consistent local data.

Implement an appropriate App Group and shared-container architecture.

Widget actions must persist even when the main application process is not running.

Do not rely exclusively on JavaScript callbacks that only execute while the app is open.

Implement safe shared persistence, avoiding concurrent database corruption and stale widget states.

Widgets must work without internet access.

Update widgets after relevant local data changes and reconcile widget-originated mutations into the main application and optional GitHub synchronization system.

Respect WidgetKit timeline and refresh budgets.

# PHASE 8 — LOCK SCREEN DAILY TRACKER WIDGET

Create a rectangular Daily Tracker widget using the iOS `accessoryRectangular` widget family.

This is the rectangular widget occupying approximately two circular widget slots underneath the iOS lock screen clock.

## 8.1 Preferred layout

The widget displays today's Daily Tracker tasks.

Use a compact, clean, readable checklist.

When there are four or fewer tasks:

- Display them in a single column when the available space allows.
- Display the complete task names whenever possible.
- Show each task's completion state.
- Avoid unnecessary headers that consume valuable space.

When there are more than four tasks:

- Attempt a two-column layout.
- Display up to four entries in the left column.
- Display the remaining entries in the right column.
- If there are more than eight tasks, target seven visible tasks with the eighth position displaying an ellipsis.
- The ellipsis indicates additional tasks.

Example:

Workout          Journal

Vitamins         Read

Minoxidil        Study

Water            ...

This is the preferred layout, not permission to render unreadably small text.

Test the actual available widget dimensions on modern iPhones.

If Apple's constraints prevent displaying the requested number of tasks legibly, implement the closest usable fallback using fewer visible entries, compact task labels, a remaining-task indicator or a completion summary.

Do not silently omit tasks without indicating that more exist.

## 8.2 Interaction

Where supported by WidgetKit and the installed iOS version:

- Allow individual tasks to be checked or unchecked directly from the widget.
- Update the task's completion indicator.
- Persist the change immediately in local shared storage.
- Reflect the change in the main application.
- Queue optional GitHub synchronization.
- Do not unnecessarily launch the full application for an individual checkbox action.

Tapping non-interactive widget areas or the overflow indicator should open the Daily Tracker directly.

Use native App Intents if needed.

Respect iOS authentication requirements for actions performed while the phone is locked.

If individual lock screen interactions are unsupported or unreliable for a particular configuration, implement direct navigation into the relevant Daily Tracker screen as a fallback.

## 8.3 Appearance

The widget must:

- Fit naturally into the iOS lock screen.
- Support system-controlled monochrome and tinted appearance.
- Remain readable against different wallpapers.
- Use appropriate system typography.
- Clearly distinguish completed and incomplete tasks.
- Avoid decorative elements that waste available space.

# PHASE 9 — HOME SCREEN DAILY TRACKER WIDGETS

Implement multiple home screen widget sizes.

## Small widget — 2 × 2 app icon grid

Show:

- Today's completion progress.
- Completed tasks versus total tasks.
- A progress ring or bar.
- A compact selection of important remaining tasks.

Tapping opens the Daily Tracker.

## Medium widget — 4 × 2 app icon grid

Show:

- A compact interactive daily checklist.
- Multiple task entries.
- Completion states.
- Daily progress.
- An overflow indicator when necessary.

Use one or two columns depending on task count and available space.

## Large widget — 4 × 4 app icon grid

Create a substantially complete Daily Tracker experience directly on the iOS home screen.

Show:

- Today's tasks.
- Interactive completion controls.
- Daily progress.
- Completed and remaining task counts.
- Relevant recurring task indicators.
- As many tasks as can comfortably fit.
- A clear overflow mechanism.

If all tasks fit, show all tasks.

If the list exceeds the available widget space, display a meaningful subset with an indicator showing how many additional tasks remain.

Do not attempt unsupported scrolling inside conventional widgets.

Individual supported task actions should not require opening the application.

Opening the widget normally must navigate directly to the Daily Tracker.

# PHASE 10 — FOOD AND NUTRITION TRACKING

Preserve any existing food tracking functionality.

Where missing, implement a complete native food tracking section.

Support:

- Daily calorie goals
- Protein goals
- Carbohydrate goals
- Fat goals
- Individual food entries
- Serving sizes
- Meal categories
- Manual nutrition entry
- Saved foods
- Favorite foods
- Recent foods
- Saved meals
- Quick calorie entry
- Editing entries
- Deleting entries
- Daily nutrition history
- Automatic daily totals
- Configurable nutritional targets

Do not hardcode my personal nutrition targets as global defaults for every future user.

Allow users to configure their own targets.

Food entries and nutrition tracking must work locally without internet.

If external food databases are considered, ensure the core application remains usable without them. Do not introduce paid API dependencies without discussing them with me.

# PHASE 11 — HOME SCREEN FOOD WIDGETS

Create multiple native food tracking widgets.

## 11.1 Small nutrition widget

A compact calorie progress ring showing:

- Calories consumed
- Daily calorie target
- Remaining calories
- Visual progress

Tapping opens the Food Tracker.

## 11.2 Medium nutrition widget

This is the primary nutrition overview widget.

Preferred layout:

Left side:

- Large calorie progress ring.
- Calories consumed.
- Daily calorie target.
- Remaining calories.

Right side:

- Protein in grams and percentage of the configured daily target.
- Carbohydrates in grams and percentage of the configured daily target.
- Fat in grams and percentage of the configured daily target.

Use compact progress indicators where appropriate.

The percentage must be clearly defined as progress toward the corresponding daily macronutrient goal, not an unexplained percentage.

Example:

1,120 / 1,600 kcal

480 kcal remaining

Protein: 105 g · 75%

Carbs: 95 g · 63%

Fat: 35 g · 58%

These are illustrative values only.

## 11.3 Large interactive food widget

Investigate the maximum practical food logging functionality supported by WidgetKit and App Intents.

Where possible, implement:

- Quick-add calories.
- Logging a predefined favorite food.
- Logging a saved meal.
- Repeating a recently logged food.
- Undoing the most recent supported quick-log action.
- Viewing today's nutritional totals.
- Direct navigation to food search.
- Direct navigation to manual food entry.

Allow configurable quick-add options where supported.

Actions must persist locally even if the main application is closed.

If Apple's widget limitations prohibit full text entry, keyboard input, food search or complex forms directly inside the widget, use native interactive buttons for predefined actions and deep-link into a focused food entry screen for more complex actions.

Do not simulate unsupported functionality.

Avoid accidental duplicate logging. Provide visible feedback after supported food logging actions.

All nutrition widgets must reflect updated daily totals after changes.

# PHASE 12 — ADDITIONAL LOCK SCREEN NUTRITION WIDGETS

Implement compact optional nutrition widgets for the lock screen.

## Circular calorie widget

Display:

- Calorie progress ring.
- Remaining calories or consumed calories, depending on user preference.

## Rectangular nutrition widget

Display:

- Calories consumed versus target.
- Remaining calories.
- Compact protein, carbohydrate and fat information where readable.

## Inline nutrition widget

If supported and useful, provide a compact text representation such as:

480 kcal remaining

Tapping any nutrition widget must open the Food Tracker directly.

Allow users to select whichever widgets they want to install.

# PHASE 13 — NOTIFICATIONS AND DEEP LINKING

Preserve existing notification and reminder functionality.

Use native local notifications where appropriate.

Implement reliable deep links for:

- Daily Tracker
- Individual tasks
- Food Tracker
- Food search
- Manual food entry
- Saved meals
- Workout tracking
- Other existing sections where relevant

Widget navigation must work from:

- A terminated application.
- A backgrounded application.
- An already running application.

Handle navigation initialization correctly and avoid opening the wrong page.

# PHASE 14 — EXPO DEVELOPMENT AND PRIVATE IOS DEPLOYMENT

The initial distribution method must be private EAS internal distribution.

I do not want to publicly release ASCEND at this stage.

Configure the application so that I can build and install it directly onto my physical iPhone from my Windows development environment using Expo Application Services.

## 14.1 Development build

Configure a custom Expo development client supporting:

- Native modules
- Widget extensions
- App Groups
- Required iOS entitlements
- App Intents
- Native functionality unavailable in Expo Go

Expo Go may be useful for compatible UI development but must not be the primary testing solution.

## 14.2 EAS configuration

Create appropriate build profiles for:

### Development

- Custom Expo development client.
- Internal distribution.
- Native widget support.
- Development and debugging.

### Preview / Internal

- Standalone installable iOS application.
- Internal distribution.
- No dependency on a running Metro development server.
- All application features.
- All widget extensions.
- Local storage.
- Optional GitHub synchronization.

### Production

- Future App Store-compatible configuration.
- Production signing configuration.
- Appropriate versioning.
- No development-only functionality.

Prepare the production profile but do not publicly submit or release the application.

Use stable and consistent bundle identifiers and compatible identifiers for widget extensions and App Groups.

Avoid configurations that unnecessarily cause the loss of existing local application data during updates.

## 14.3 Private installation

Prepare the appropriate workflow for:

- Expo account authentication.
- EAS project configuration.
- Apple Developer account authentication.
- Physical iPhone registration.
- Apple certificates.
- Provisioning profiles.
- App Group capabilities.
- Widget extension signing.
- EAS cloud builds.
- Private installation links.

Verify current commands against the official EAS documentation before executing them.

Expected commands may include:

`eas build:configure`

`eas device:create`

`eas build --platform ios --profile development`

`eas build --platform ios --profile preview`

`npx expo start --dev-client`

Use the current supported equivalents if these commands change.

If my Apple Developer credentials, Expo authentication or physical device registration require my participation, ask me only when that specific action becomes necessary.

Do not revoke or replace existing Apple signing credentials that may be used by my Flight App.

Do not initiate unnecessary paid builds or subscriptions.

Configure private build artifact access where supported.

## 14.4 Future updates

Document how I can:

- Install the initial application.
- Install updated builds.
- Update JavaScript functionality.
- Update native widgets.
- Rebuild when native changes require it.
- Renew provisioning before expiration.
- Preserve existing application data.
- Recover data if the application needs to be reinstalled.

Investigate EAS Update for compatible JavaScript and asset updates.

Clearly distinguish changes that can be delivered over the air from changes requiring a new native build.

# PHASE 15 — FUTURE PUBLIC APP STORE RELEASE

Although the initial application is private, prepare its architecture for an eventual public release.

Requirements:

- No mandatory GitHub account.
- No mandatory cloud synchronization.
- No hardcoded personal information.
- No hardcoded personal repositories.
- No shared personal credentials.
- No test data in production.
- No dependency on my private ASCEND-Data repository.
- A proper first-launch experience.
- User-configurable preferences and goals.
- Clear privacy controls.
- Data export.
- Data deletion.
- Optional cloud integration.
- Accessibility.
- Appropriate privacy descriptions.
- App Store-compatible native capabilities.
- Dependency license compliance.
- Appropriate application versioning.
- Maintainable source code.

A new user must be able to install ASCEND and use all core functionality entirely locally.

GitHub synchronization must be an advanced optional feature.

Do not create a mandatory centralized backend.

Prepare for future App Store distribution without submitting anything publicly or activating unnecessary services.

# PHASE 16 — TESTING AND QUALITY ASSURANCE

Do not declare the project complete simply because the application compiles.

Perform comprehensive testing.

## Application testing

Verify:

- Every existing screen and feature.
- Navigation.
- Animations.
- Layouts.
- Keyboard behavior.
- Safe-area handling.
- Application restart persistence.
- Offline functionality.
- Local storage migrations.
- Data import and export.
- Notification behavior.
- Error handling.
- Accessibility.
- Performance.

## Widget testing

Verify:

- Widgets appear in the actual iOS widget gallery.
- All intended widget sizes are available.
- Lock screen widgets function correctly.
- Home screen widgets function correctly.
- Task checkboxes persist.
- Widget actions work while the main application is terminated.
- Food quick-add actions persist.
- Nutrition totals update correctly.
- Widget deep links work.
- Widgets handle zero tasks.
- Widgets handle one to four tasks.
- Widgets handle five to eight tasks.
- Widgets handle more than eight tasks.
- Widgets handle unusually long task names.
- Widgets handle completed tasks.
- Widgets handle midnight and daily resets.
- Widgets remain readable in different iOS appearance modes.
- Widgets handle offline usage.

## Synchronization testing

Verify:

- Local-only usage.
- Initial connection to an existing repository.
- Initial connection to an empty repository.
- Data import.
- Local-to-remote synchronization.
- Remote-to-local synchronization.
- Concurrent modifications.
- Conflicts.
- Deleted records.
- Interrupted synchronization.
- Invalid credentials.
- GitHub rate limits.
- Offline changes.
- Widget-originated changes.
- Reconnection.
- Prevention of duplicate entries.
- Prevention of data loss.

Use temporary test data and isolated test repositories.

Do not experiment destructively with my production ASCEND-Data repository.

## Automated checks

Implement appropriate automated tests covering:

- Business logic
- Data persistence
- Task recurrence
- Daily resets
- Nutrition calculations
- Synchronization
- Conflict resolution
- Data migrations
- Native widget-related persistence

Run linting, TypeScript checks, relevant unit tests, integration tests and Expo dependency diagnostics.

Fix discovered errors before declaring completion.

# PHASE 17 — VISUAL REVIEW

Manually review the actual rendered application and widget layouts wherever the development environment permits.

Check every important screen against the original ASCEND visual identity.

Do not settle for a generic functional prototype.

Specifically check for:

- Incorrect spacing
- Visual inconsistency
- Clipped elements
- Overflow
- Poor typography
- Broken animations
- Excessive blur
- Unreadable text
- Poor contrast
- Unexpected scrolling behavior
- Incorrect widget dimensions
- Inconsistent task states
- Incorrect nutrition calculations

Where Windows prevents local iOS simulation, use EAS cloud builds and physical-device testing.

Do not claim physical-device verification unless it has actually occurred.

If my participation is required for screenshots or physical testing, provide specific instructions and continue with all other independent work.

# PHASE 18 — DOCUMENTATION AND HANDOFF

Maintain persistent documentation throughout implementation.

Create:

- README.md
- AGENTS.md
- ASCEND_APP_IMPLEMENTATION_PLAN.md
- ARCHITECTURE.md
- DATA_SCHEMA.md
- SYNC_ARCHITECTURE.md
- WIDGET_ARCHITECTURE.md
- DEVELOPMENT.md
- DEPLOYMENT.md
- TESTING.md
- SECURITY.md
- CHANGELOG.md
- PROJECT_STATUS.md

Documentation must explain:

- How the application works.
- How to start development.
- How the repositories relate to each other.
- How local storage works.
- How GitHub synchronization works.
- How data conflicts are resolved.
- How native widgets work.
- How to install the app on my iPhone.
- How to create future builds.
- How to update the application.
- How to restore backups.
- How to prepare a future public release.
- Known limitations.
- Remaining physical-device verification requirements.

Keep PROJECT_STATUS.md current so that another Codex session can resume without losing context.

# NON-NEGOTIABLE REQUIREMENTS

1. Preserve the existing ASCEND website.
2. Never modify the Flight App.
3. Preserve existing personal data.
4. Create a separate native ASCEND application.
5. Maintain compatibility with ASCEND-Data.
6. Use local-first storage.
7. Make GitHub synchronization optional.
8. Do not require an account for local usage.
9. Implement actual native iOS widgets.
10. Implement interactive task completion wherever technically supported.
11. Implement calorie and macronutrient widgets.
12. Implement practical interactive food logging widgets.
13. Preserve ASCEND's premium glassmorphism visual identity.
14. Keep the Daily Tracker as the homepage.
15. Support private EAS distribution.
16. Prepare for a potential future public release.
17. Do not publicly release or submit the application.
18. Do not introduce unnecessary recurring infrastructure costs.
19. Do not expose credentials or private information.
20. Do not claim unsupported or untested functionality is working.
21. Do not leave incomplete screens, fake controls or placeholder features.
22. Continue autonomously unless genuinely blocked by credentials, permissions, costs, device access or an important irreversible decision.

# DEFINITION OF DONE

The project is complete when ASCEND is a polished, fully functional native iOS application that:

- Preserves the functionality and identity of the existing dashboard.
- Can be installed privately on my physical iPhone.
- Runs independently without a development server.
- Automatically saves all data locally.
- Works offline.
- Optionally synchronizes with ASCEND-Data.
- Supports reliable bidirectional desktop and mobile synchronization.
- Provides native home screen and lock screen widgets.
- Supports interactive task completion.
- Displays accurate calorie and macronutrient information.
- Supports practical food logging through native widgets.
- Can be maintained and updated without losing user data.
- Is architecturally suitable for a future public App Store release.

Report any remaining Apple-imposed limitations, unverified physical-device functionality or unavoidable technical compromises explicitly.

Begin with Phase 0 now.

Remember: install and verify the skills, save the complete implementation plan, then STOP and instruct me to restart Codex. Do not begin application implementation until I return and type "Continue".
---

# Phase 0 handoff — 2026-11-28

## Status and resume instruction

Phase 0 skill installation is complete. **Stop here. Do not write application code or begin Phase 1 until the user restarts Codex and says "Continue".** On resumption, read this entire file, the applicable installed skills, `AGENTS.md`, `DESIGN.md`, and the existing website code. Then perform the existing-project audit and continue through the implementation phases without repeating installation.

This document contains the user's complete original specification above this handoff. The ASCEND website is currently on `main` at commit `27a1d8f` and was clean before this handoff file was created. Phase 0 made no website runtime changes, did not touch Flight App or ASCEND-Data, and did not create ASCEND-App. The website remains deployed by GitHub Pages. The user wants ASCEND website changes pushed directly to `main` so they can check them on an iPhone. The new native app must live in a separate project/repository and be privately distributed through EAS; pushing website documentation to `main` does not install an iOS app.

## Installed skills and sources

### Official Expo

Installed the Codex-compatible official Expo plugin `expo2@openai-curated-remote` version `1.15.5`, following Expo's current Codex instructions at https://docs.expo.dev/skills/. The plugin is enabled and its 23 skill files are present under `C:\Users\bacha\.codex\plugins\cache\openai-curated-remote\expo2\1.15.5\skills`:

- `expo-overview`
- `expo-web-to-native`
- `expo-project-structure`
- `expo-native-ui`
- `expo-design-system`
- `expo-animation`
- `expo-ui`
- `expo-router`
- `expo-data-fetching`
- `expo-module`
- `expo-examples`
- `expo-dom`
- `expo-dev-client`
- `expo-upgrade`
- `expo-app-clip`
- `expo-brownfield`
- `eas-app-stores`
- `eas-hosting`
- `eas-observe`
- `eas-simulator`
- `eas-update`
- `eas-update-insights`
- `eas-workflows`

Source repository: https://github.com/expo/skills/tree/main/plugins/expo/skills. All 14 skills explicitly listed in the request are included; the additional official EAS/upgrade/simulator skills cover build automation, internal distribution, Windows-side iOS simulation, updates, and diagnostics. There is no separate `expo-widgets` skill in this collection. Official widget documentation and the Swift `widgetkit` skill will cover it.

Installed the separate official package skill `expo-sqlite` from https://github.com/expo/expo/tree/sdk-58/packages/expo-sqlite/skills/expo-sqlite with the official Codex skill installer. Its `SKILL.md` exists at `C:\Users\bacha\.codex\skills\expo-sqlite\SKILL.md`. This skill is recommended by the current Expo SQLite documentation and covers local persistence. No application package was installed during Phase 0.

### Swift and native iOS

Source: https://github.com/dpearson2699/swift-ios-skills/tree/main/skills, pinned to reviewed commit `8d90fd121a263355a4fb44fd082af1416a5c1c2a`. Installed with the official Codex skill installer to `C:\Users\bacha\.codex\skills` after checking current identifiers and inspecting their documentation and bundled files. All 17 `SKILL.md` files exist:

- `widgetkit`
- `app-intents`
- `swiftui-patterns`
- `swiftui-layout-components`
- `swiftui-liquid-glass`
- `swift-architecture`
- `swift-concurrency`
- `swift-security`
- `background-processing`
- `ios-networking`
- `ios-accessibility`
- `swift-testing`
- `app-store-review`
- `swiftui-performance`
- `authentication`
- `cryptokit`
- `swift-codable`

The reviewed skills are Markdown guidance and examples; no bundled install scripts were required. A targeted review found no commands requesting elevated permissions or credential access. The repository uses the PolyForm Perimeter 1.0.0 license; review the license for any future redistribution of its content. `activitykit` was inspected but not installed because the specification requests conventional home/lock-screen widgets, not Live Activities. Install it later only if that scope changes. The SwiftUI-specific skills are references for native Swift extensions and should not override the Expo/React Native architecture.

### Existing design skills

Previously installed and verified for ASCEND: `impeccable` and `ui-ux-pro-max` under `C:\Users\bacha\.agents\skills`, and `frontend-design` under `C:\Users\bacha\.codex\skills`. Sources: https://github.com/pbakaus/impeccable, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill, and https://github.com/anthropics/skills/tree/main/skills/frontend-design. All three still have `SKILL.md` files. Use them for visual and UX work alongside the Expo/native skills.

### Other skill discovery

Reviewed the current official Expo catalog and the native Swift repository. The official Expo plugin plus `expo-sqlite`, the targeted Swift skills, and the already-installed design skills cover the requested React Native, TypeScript-adjacent Expo patterns, mobile UX, persistence, widgets, networking, authentication, accessibility, security, and testing. No additional third-party skill is necessary now. Use official documentation as the technical authority when a skill and current platform API disagree.

## Installation results and verification

- `codex plugin list --json` reports `expo2@openai-curated-remote` version `1.15.5` installed and enabled.
- Verified all 23 Expo plugin skill directories contain `SKILL.md`; all 14 explicitly requested Expo skill names are present.
- Verified all 17 selected Swift skill directories contain `SKILL.md`.
- Verified the separate `expo-sqlite` skill and the three pre-existing design skills contain `SKILL.md`.
- Installation failures: **none**.
- Codex restart is required for the current desktop chat's skill catalog to discover the newly installed skills reliably. No manual permission approval is known to be required for the skills. Future EAS and Apple account/device/signing steps may need user participation, but none were requested or attempted in Phase 0.

## Technical reference map

Use these current official references at implementation time and recheck versions and feature support before choosing packages or commands:

- Expo skills and Codex plugin: https://docs.expo.dev/skills/
- Expo SDK and guides: https://docs.expo.dev/
- Expo widgets: https://docs.expo.dev/versions/latest/sdk/widgets/ (current page is SDK 58; `expo-widgets` is unavailable in Expo Go; interactive widget actions run in an isolated runtime, and app listeners alone cannot persist actions when the app is closed)
- Expo SQLite and package skill: https://docs.expo.dev/versions/latest/sdk/sqlite/
- Expo SecureStore: https://docs.expo.dev/versions/latest/sdk/securestore/
- Expo Router: https://docs.expo.dev/router/introduction/
- Development builds: https://docs.expo.dev/develop/development-builds/introduction/
- EAS Build: https://docs.expo.dev/build/introduction/
- Internal distribution: https://docs.expo.dev/build/internal-distribution/ (iOS ad hoc builds require device registration; installation URLs are accessible to holders by default unless the Expo project setting restricts them)
- Apple WidgetKit: https://developer.apple.com/documentation/widgetkit
- Interactive widgets: https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities
- Apple widget HIG: https://developer.apple.com/design/human-interface-guidelines/widgets
- App Intents: https://developer.apple.com/documentation/appintents
- App Groups: https://developer.apple.com/documentation/xcode/configuring-app-groups
- GitHub REST API: https://docs.github.com/en/rest
- Official Codex skill installer: https://github.com/openai/skills/tree/main/skills/.system/skill-installer

## Remaining implementation roadmap

1. **Phase 1 audit:** inspect actual ASCEND source, data formats, sync behavior, all screens, and optionally read only Flight App Expo configuration if accessible. Treat source as authority where the specification mentions an obsolete feature such as Vision Board.
2. **Phase 2 structure:** create a separate ASCEND-App project and private repository, keeping ASCEND website and ASCEND-Data separate and unchanged except for reviewed compatibility work.
3. **Phases 3–4 native UI:** implement every real website feature in React Native/Expo, with Daily Tracker as home, while preserving identity and interaction quality. Record any newly requested feature absent from the website as explicit new work.
4. **Phases 5–6 data:** build local-first durable storage, migrations, file handling, backup/restore, secure optional GitHub configuration, and compatible bidirectional sync. Test against fixtures or isolated test repositories, never production ASCEND-Data.
5. **Phases 7–12 widgets:** establish App Group persistence and real WidgetKit/Expo widget extensions; implement Daily Tracker home/lock-screen widgets and nutrition widgets with persistent interactions and tested deep links. Check isolated widget runtime and Apple limits before choosing native/Expo implementation per widget.
6. **Phases 13–15 delivery:** add native notifications/deep links, configure EAS development/preview/production profiles, privately install on a registered iPhone after user participation, and prepare architecture for future public release without submitting the app.
7. **Phases 16–18 QA and handoff:** run automated and device checks, review rendered screens and widgets, document verified capabilities and limits, maintain the required architecture/deployment/security/status files, and only declare completion after physical-device confirmation where required.

## Important implementation constraints

Never change the Flight App. Never test writes or migration on real ASCEND-Data. Never store personal tokens in source or logs. Preserve ASCEND web behavior and data compatibility. Do not claim widget persistence, Apple signing, or physical iPhone behavior has been verified before actual native builds and device tests. Keep the website on its existing `main` deployment workflow. For ASCEND-App, choose a stable bundle identifier and app group deliberately before the first signed install to protect future local data continuity. Do not initiate a paid build, account upgrade, public submission, or destructive data action without the user being involved at that concrete step.
