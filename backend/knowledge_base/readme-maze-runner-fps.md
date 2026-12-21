# readme-maze-runner-fps

## What It Is

Maze Runner FPS is a multiplayer first-person maze shooter written in Rust, in the spirit of the classic Maze Wars, played over a client-server architecture using UDP. It was a two-person team project on the 01Founders programme. Its code is public at github.com/Pinkish-Warrior/multiplayer-fps.

Players spawn at a random open point in a 16x16 maze and explore in first person. Shooting another player scores a kill, and the first to reach 10 kills wins the match. Fuel drains over time, and running out of fuel or being shot sends a player back to a new spawn point. There are three levels of increasing difficulty.

## Who Built What

Ibraheem Youssef led the project and owned the server: the UDP listener, the game tick, the player registry and the state broadcast.

Tania worked mainly on the front end, the client crate: the first-person renderer, which began as a raycaster and was later moved to Macroquad's 3D drawing, the window and input, the HUD with its mini-map and FPS counter, and the client side of the networking. The two of them agreed the shared packet protocol and map format together before either started on their own part. Tania also wrote the project's security audit, the game specification and the delivery schedule.

Most commits in the repository are under Ibraheem's account, including work they did together, so the commit history undercounts Tania's part.

## Architecture

The project is a Cargo workspace with three crates: shared (map and network packet types used by both sides), server (the authoritative game server) and client (the graphical client).

The server runs on Tokio, Rust's async runtime, and broadcasts the game state to every client roughly 60 times a second (a 16 ms tick). The client is built with Macroquad and sends player input to the server over UDP. Packets are serialised with the compact binary format postcard rather than JSON. The server can be run in Docker, so hosting a match needs no Rust installation.

## Security Decisions

Using UDP means any machine can send a packet claiming to come from any address, so the team wrote a security document covering the risks and mitigations, and the server applies several of them. Packets larger than 256 bytes are rejected before they are decoded. Each player gets a session token when they register, and packets with the wrong token are dropped. Each input packet carries a sequence number, and the server drops anything older than the last one it accepted, which blocks replayed packets.

## Summary

Maze Runner FPS shows Tania working in a two-person Rust team, owning the client side of a real-time UDP game while agreeing a shared protocol with her teammate, and documenting the security risks of UDP networking.
