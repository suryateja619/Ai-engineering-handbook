package main

import "fmt"

func main() {
    words := []string{"bug", "issue", "code", "other"}
    scores := []float64{0.52, 0.25, 0.15, 0.08}
    best := 0
    for i := range scores {
        if scores[i] > scores[best] {
            best = i
        }
    }
    fmt.Println(words[best])
}
