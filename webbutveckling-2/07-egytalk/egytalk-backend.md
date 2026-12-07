## Bild 1

````text
API = /api/adduser.php
method = "post"
table: user
response:
{"success": true/false}
Lägg till användare
````

## Bild 2

````text
API: api/auth.php
method: "post"
tabell: user
response:
{
   "auth": true/false,
   "userdata": {
      "uid": …,
      "firstname": …,
      "surname" : …
   }
}
Logga in
````

## Bild 3

````text
Spar ett inlägg
API: api/addpost.php
method: "post"
table: post
response:
{"success": true/false}
````

## Bild 4

````text
Spar en kommentar
API: api/addcomment.php
method: "post"
table: comment, user
response:
{"success": true/false}
````

## Bild 5

````text
Rendera inlägg (posts) och kommentaret
API-Hem: api/getallposts.php
API-Flow:api/getposts.php
method: "get"
table: post/comment/user
response: nästa sida
````

## Bild 6

````text
[
  {
    "pid": 8,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Skall på konsert i kväll. Häng på!",
    "date": "2022-11-01 17:39:15",
    "firstname": "Anders",
    "surname": "Larsson",
    "username": "LaAn",
    "comments": [
      {
        "cid": 3,
        "pid": 8,
        "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
        "comment_txt": "Test 1",
        "date": "2022-11-02 09:07:51",
        "firstname": "Henrik",
        "surname": "Bygren"
      },
      {
        "cid": 5,
        "pid": 8,
        "uid": "9d6e1ae5-59ea-11ed-a460-0242c0a81002",
        "comment_txt": "Jepp! Du har rätt.",
        "date": "2022-12-02 08:24:17",
        "firstname": "Björn",
        "surname": "Öberg"
      }
    ]
  },
  {
    "pid": 1,
    "uid": "4f998b98-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Hej",
    "date": "2022-10-30 15:01:02",
    "firstname": "Henrik",
    "surname": "Bygren",
    "username": "byhe",
    "comments": []
  },
  {
    "pid": 3,
    "uid": "4f999910-585e-11ed-807c-0242ac1e0003",
    "post_txt": "Kalle!",
    "date": "2022-10-27 15:01:54",
    "firstname": "Anders",
    "surname": "Larsson",
    "username": "LaAn",
    "comments": [
      {
        "cid": 2,
        "pid": 3,
        "uid": "ffa6fbc4-59bf-11ed-bf0e-0242ac1f0002",
        "comment_txt": "Bra",
        "date": "2022-11-02 07:27:15",
        "firstname": "Lisa",
        "surname": "Svensson"
      }
    ]
  }
]
````

## Bild 7

````text
Lista "väner". Egentligen alla användare
API: api/getusers.php
method: "get"
table: user
response:
[
{
"uid":"708023f4-bfae-11ed-88be-0242c0a85005",
"firstname":"Nina",
"surname":"Asher"},
{
"uid":"1180012d-57f3-4dc4-9086-93fca942ba37",
"firstname":"Astrid",
"surname":"Bygren"
}
]
````
