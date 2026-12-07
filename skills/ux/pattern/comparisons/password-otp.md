# Password / OTP

[Password](../patterns/password-field.md) vs [OTP](../patterns/otp-input.md) · Input and forms

- Decide: Does the user set it and keep using it? — If so → Password; If it is sent for one use → OTP
- Question (ko): 반복해 쓰는 비밀번호일까, 일회성 인증번호일까?

Entering a secret used again and again versus a one-time code.

- Try: Compare a password you chose with a code received by text message.

## Shared

- Handles the value so others cannot see it.
- Used to confirm who the user is.
- Should not block pasting or autofill.

## Differences

| Label | Password | OTP |
| --- | --- | --- |
| Lifetime | Until it is changed | Once, then it expires |
| Set by | The user | Sent by the service |
| Format | Any letters, digits and symbols | Four to six digits |
| Field | One masked field | One box per digit, numeric keypad |
