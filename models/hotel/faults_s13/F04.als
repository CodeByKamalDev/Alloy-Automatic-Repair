sig Room {}
sig Guest { stays: set Room }

fact OneRoomPerGuest {
  all g: Guest | lone g.stays
}

fact RoomExclusive {
  all r: Room | one stays.r
}

fact UsedHotel {
  lone Guest
}

fact NoStrandedGuests {
  all g: Guest | some g.stays
}
