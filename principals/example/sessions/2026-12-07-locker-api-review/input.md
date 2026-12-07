# Locker pickup API: design note (invented example)

Example Lockers Ltd (fictional). Draft 0.2.

## What it does

A customer collects a parcel by entering a six-digit pickup code at the locker. Delivery
partners call our API to create a parcel and receive the code, which we send to the
customer by SMS.

## Endpoints

- `POST /parcels`: a delivery partner creates a parcel. Authenticated with a static API
  key per partner, sent in a request header.
- `POST /lockers/{id}/open`: the locker sends the code entered on its keypad; if it
  matches, the door opens.
- `GET /parcels/{id}`: returns parcel status, the locker address and the pickup code, so
  that partners can show it in their own apps.

## Decisions

- Pickup codes are six digits and valid for 72 hours.
- There is no limit on wrong code attempts, because customers mistype on the keypad.
- Partner API keys never expire; rotation is done by support on request.
- Locker requests are signed with a per-locker secret stored on the locker controller.
- Logs keep the full request body for 90 days to help support.
