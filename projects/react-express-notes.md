# React and Express notes app

**Milestone:** August 31, 2025  
**Status:** Local full-stack learning prototype; deletion was not verified  
**Tools:** React, Vite, Node.js, Express, Axios

## Problem

I wanted a simple notes application where the browser could send requests to a backend to manage notes, instead of keeping all application logic in the interface. For this learning project, I intentionally chose not to introduce a database.

## My contribution

I worked on the frontend and backend setup and tested the application locally with AI-assisted development. I investigated why the frontend would not start and then tested the note deletion workflow.

## Evidence from local testing

| Check | Recorded result |
| --- | --- |
| First frontend launch | npm could not find the package manifest in the selected directory. |
| Second frontend launch | Vite started, but reported that the Axios import could not be resolved. |
| Note deletion | I reported that deletion did not work. |

These were separate observed problems: launching the development server was not enough to demonstrate that the frontend could build or that an operation worked across the API boundary.

## What I learned and what remains

A useful follow-up test would create a fictional note, check that it is returned by the API, delete it, then request the list again and check that the note is absent. The browser should reflect the API result rather than merely hiding an item.

The archived development notes verify the troubleshooting steps and the deletion issue, not a completed fix or an end-to-end CRUD test. The intended storage was temporary; I am not claiming database persistence, production deployment, or successful account management. This case study documents the learning project without publishing source files or personal data.
