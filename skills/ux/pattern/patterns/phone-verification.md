# Phone Verification · 휴대폰 본인인증

- Slug: `phone-verification` · Kind: component · Category: `finance` (Money and verification)
- Summary: Confirm a code sent to your phone number before the timer runs out.
- Summary (ko): 통신사와 번호로 받은 인증번호를 제한 시간 안에 확인

An identity check where someone picks their carrier, gets a code sent to their phone number and types it back before time runs out. The code field appears only after the code is sent, and an expired code has to be sent again.

## When to use

- Confirming a real person when signing up or opening an account.
- Checking who someone is by phone after they forget a password.
- Payments and transfers where law or rules require an identity check.

## When not to use

- Checking again on every sign-in (use a PIN or biometrics).
- Simple contact checks that only need the number (use an OTP input alone).
- Services with many users abroad (picking a carrier only fits one country).

## Accessibility

- The carrier choice is radio buttons grouped by fieldset and legend, so it is read as a single choice.
- Give the code field autocomplete="one-time-code" so the texted code fills in on its own.
- Do not read the timer every second; say so in the status message only once time is up.

## Alternatives

- [OTP Input](otp-input.md) — Only checking a code sent by text.
- [PIN Pad](pin-pad.md) — Quickly re-checking someone already verified.

## Upstream

[React demo and source](https://github.com/ydj515/ui-pattern-atlas/tree/8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4/src/entities/pattern/catalog/phone-verification)
