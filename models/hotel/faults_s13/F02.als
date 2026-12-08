sig Room {}
sig Guest { stays: set Room }

fact RoomExclusive {
  all r: Room | lone stays.r
}

fact UsedHotel {
  some Guest
}

fact NoStrandedGuests {
  all g: Guest | some g.stays
}
