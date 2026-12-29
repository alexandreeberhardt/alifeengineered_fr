# Why hasn't AI availability been solved yet?

- Lien : https://www.youtube.com/shorts/4mq9Atkh_h8
- Date : 2026-12-02
- Durée : 1:42

[0:00] I think availability is and distributed systems on the whole are still a very complex beast. I mean, even wrapping your mind around the magnitude of some distributed systems and all the data that has to transfer between the systems, the network components, getting every single machine to behave the same. This is a very difficult problem that there's a reason why people with the title distributed systems engineer, which is few, but are very well compensated. I think in GitHub's case specifically, and OpenAI too, like these companies are genuinely dealing with crazy scaling. I think GitHub has failed to tell the story properly. At one point

[0:34] they did put out a tweet basically saying, you know, repository creation volume, commit volume, push volume, pull volume are all up like crazy high. >> An order of magnitude. >> Yes. When I was at Amazon, it was one commit per day. That was the standard. And I had one commit per day, and I was like top 5% of my org because most people were still only doing two commits per week. Now I look at my GitHub, it's 30 40 commits per day because I just tell my client to commit every time it does something that's like a worthy checkpoint. That is just not the same thing that GitHub was designed for. And fundamentally, when you take these large scale distributed systems and yeah, like

[1:06] you said, an order of magnitude of change, that's what we're dealing with here. And I think it's very easy to say GitHub developers are shipping slop. I don't think that's the case at all. I think they're working very very hard to 10x their scalability and they're dealing with, you know, in some cases limited compute, limited resourcing, and just an explosion in traffic that the underlying system wasn't designed for. So I think they'll survive this, but I also think we're going to see competitors like Cursors Origin or Anthropic Vibe coding their own Git last week as like legitimate things that people decide to do. >> Linear used to track the work. Now it reviews it too. Check out diffs at

[1:40] linear.com/ale.
