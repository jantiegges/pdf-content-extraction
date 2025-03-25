```
Sequence Modeling

Goal: Predicting or generating a sequence of data points.  This sequence can
be composed of any type of data, e.g. text, speech, images, or time series
data.

            N
            \prod p ( y _ { t } | y _ { 1 : t - 1 }, X _ { 1 : T } )
            t=1
`,
	with input sequence x$_{1 : T}$ , previous elements in the target sequence y$_{1 : t - 1}$ and
	current target y$_{t}$ and time step t.

	Optimization: Typically, log-likelihood is used as a loss function during model
	optimization:
                N
                - \sum _ { t = 1 } ^ { T } \log p ( y _ { t } | y _ { 1 : t - 1 }, X _ { 1 : T } )
                t=1
```