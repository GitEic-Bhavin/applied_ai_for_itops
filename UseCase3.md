Use Case 3: How to forecasts Time Series data for ITOps
---

What is Time Series ?

- Time Series is a series of data points indexed in time order.

- Ex. Total Emails every minutes in an email server.

What is Service Request Load ForeCasting ?

- Service - Cloud resources, APIs, Access etc.

- Provide few resource access may cause degradations and service failure.

- `Service load forecastings` predicts expected future workload by time.

- Load patterns is usually time series.

- Time series forecasting predicts future workloads based on previously observed values.

- Ex. No. of request loads, Storage usage, APIs Hits, Transcation load.


Recurrent Neural Network RNN
---

- RNN is an class of artificial neuron networks that models a temporal sequence.

`Temporal Sequence` - is a set of data points where the **order** and **timing** are related.

**temporal** = Related to time.
**sequence** = specific order.

In many types of AI, the models looks at one piece of informations at a time(like a single photo) and doesn't matter about what it saw 5 minutes ago.

But in **RNN**, the model has a **Memory**.It knows that what heppens now is often a result of what happened before.

Long Short-Term Memory (LSTM)
---

`Standard RNNs` have a bit of a "short-term memory" problem. As a `sequence gets longer`, they tend to `forget what happened at the very beginning`. 

Long Short-Term Memory `(LSTM) networks` were designed to fix this by acting like a smart filter for informations.

Train Model
---

## Step1 - Load Data

![alt text](loaddata.png)

- We have hourly data for last 5 weeks.

- Each day = 24 hr * 7 Days * 5 Weeks = 840 Datas.

- We have 840 Datas for last 5 weeks for hourly.

- After Load data we will start with `First day means 24 Hrs Data Points` to plot data.

- After that we will do the same things patterns for fist weeks which is `168 Data Points`.

- Finally we will do this for all the 5 Weeks.

## Step2 - Ploat Data for 1st Day, 1 Week and all 5 Week.

![alt text](pdata.png)

- Results

![alt text](dweekrs.png)

- We can see for 1st Days, In the Afternoons days, the load is high and in night load is low.

- For 1st Week, we can see that, Mon to Fri the load patterns repeats as for daily and in weekends the load is slow downs.

- All 5 Weeks Results

![alt text](a5wr.png)


## Step3 - Scale the Request

- If we have a map of a giant mountain and a map of a small hill, they are different sizes in real life. 

- But if we "scale" them to fit on the same size phone screen, we can compare their shapes much more easily.

`StandardScaler` - performs a transformation called Standardization (or Z-score normalizations). 

| Time | Raw Requests (Actual Count) | Scaled Requests (Standardized) |
| ---- | --------------------------- | ------------------------------ |
| 8:00 AM | 100,-1.0 |
| 9:00 AM | 500 (Spike! 📈),2.0 |
| 10:00 AM | 100,-1.0 |

**StandardScaler** is doing exactly this. It looks at all your data, finds the average, and then re-writes every number based on how far away it is from that average.

- LSTMs love this because they don't get distracted by how big the numbers are; they can focus entirely on the vibe or the trend of the sequence.

```python
scaled_requests=scaler.fit_transform(requests)
print("Request Range after scaling : " , 
          min(scaled_requests),
          max(scaled_requests))
```

- This fit_transform will fit all of your data of all 5 weeks means scale fit it.

- Now its scaled and we will compaire min and max value of this scaled value after scaled.

**lookback** - is the amount of past data the model is allowed to see to make a single prediction for the future.

- If you want to predict the next word in the sentence "The cat sat on the...", you need to look back at the previous words to know the context.
- If your lookback was only 1 word, you'd only see "the," which isn't enough information. If your lookback was 5 words, you'd see the whole phrase and easily guess "mat" or "floor."

`lookback = 24 * 7` - means the model looks at the last 168 hours (exactly one full week) of data to predict what will happen in the very next hour.

![alt text](ascale.png)

## Step4 - Seperate Train data and Test data

- As we learned that to train model and see how model is predicting for next data.

- For that we used first 80% of data to train model and rest of 20% of data to predict data from this trained model.

- We will use same concept by seperating train data and test data

```python
#Separate training and test data
train_requests = scaled_requests[0:train_size,:]
```

- `train_size` is 1st week 4.

- Test data

```python
#Add an additional week for lookback.
test_requests = scaled_requests[train_size-lookback:,:]
```

- This means, train_size = 24*7*4 = 672

- lookback = 24*7.

- `[train_size - lookback:]` == `672 - 168 = 504`.

- That means from row or data from 504 == data from week 4 is starting from 504

- So we are telling to modle, to lookback trained data of week 4 only. To use this trained data to predict the week 5 data by model itself , to see how model is behavioring to predict next week 5 data.

![alt text](spdata.png)

## Step5 - Build LSTM Model with Keras

### Step 5.1 - Create dataset

```python
#Prepare RNN Dataset. 
#Each data point (X) is linked to the previous data points of size=lookback
#The predicted value (Y) is the next point

def create_rnn_dataset(data, lookback=1):
    
    data_x, data_y = [], []
    for i in range(len(data)- lookback -1):
            #All points from this point, looking backwards upto lookback
            a = data[i:(i+ lookback), 0]
            data_x.append(a)
            #The next point
            data_y.append(data[i + lookback, 0])
    return np.array(data_x), np.array(data_y)

#Create X and Y for training
train_req_x, train_req_y = create_rnn_dataset(train_requests,lookback)

#Reshape for use with LSTM
train_req_x = np.reshape(train_req_x, 
                         (train_req_x.shape[0],1, train_req_x.shape[1]))

print("Shapes of X, Y: ",train_req_x.shape, train_req_y.shape)
```

This functions is taking 2 params, 1. train_requests, 2. lookback

train_requests = `#Separate training and test data train_requests = scaled_requests[0:train_size,:]`

Which output is  `(672, 1)`

`for i in range(len(data) - lookback -1)`

`for i in range(len(672, 1) - 168 - 1)`

- `for i in range(672 - 168 - 1) = range(0,672) - 167 = 0,672 - 167 = 503 , it will take 502 only bcz of range.`

- So loops will runs for 0 to 502 times

- while i is 0 from range of 0 to 502

- while i is 0

- a = data[i:(i+ lookback), 0]

- This will [0: 0+168] = 0:168

- While i is 1

- [1: 1+168] = 1:169

- This will iterate till 502.

- At end while i is 502, [502: 502+168] = data[502:670]

-  **For Y**`data_y.append(data[i + lookback, 0])` - 0 to 502


| I Iterator | X (Input) | Y (Target) |
| ---------- | --------- | ---------- |
| i = 0 | Hours 0 to 167 (Week 1 Start) | Hour 168 |
| i = 1| 1 to 168 | Hour 169 |
| i = 2 | 2 to 169 | Hour 170 |
| i = 3 | 3 to 170 | Hour 171 |
| i = 4 | 4 to 171 | Hour 172 |
| .... | .... | .... |
| i = 502 | 502 to 669 | Hour 670 |

![alt text](lstmb   .png)