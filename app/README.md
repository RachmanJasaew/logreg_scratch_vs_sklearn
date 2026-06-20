# Run World Cup

Every kilometer you run helps your country win. Flutter app backed by Supabase.

## Setup

1. Install the [Flutter SDK](https://docs.flutter.dev/get-started/install) (stable channel).
2. Create a project at [supabase.com](https://supabase.com).
3. Copy `.env.example` to `.env` and fill in your project's URL and anon key:
   ```
   cp .env.example .env
   ```
4. Install dependencies:
   ```
   flutter pub get
   ```
5. Run the app:
   ```
   flutter run
   ```

## Project structure

- `lib/main.dart` — app entry point, loads `.env` and initializes Supabase.
- `lib/app.dart` — root widget and screens.
